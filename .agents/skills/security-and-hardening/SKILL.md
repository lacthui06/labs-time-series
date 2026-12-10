---
name: security-and-hardening
description: Bảo vệ mã nguồn và dữ liệu trước các lỗ hổng bảo mật (OWASP Top 10, bảo vệ secret, validate input tại biên, chống SSRF, kiểm toán chuỗi cung ứng thư viện, quyền riêng tư và an toàn đầu ra AI/LLM).
---

# security-and-hardening

## 1. Tổng quan

Bảo mật không phải là bước đánh bóng thêm vào lúc sắp phát hành, mà là ràng buộc kiến trúc trên từng dòng code tiếp xúc với dữ liệu người dùng, xác thực, tệp tin hoặc dịch vụ bên ngoài. Trong kỷ nguyên tích hợp AI/LLM, bề mặt tấn công còn mở rộng sang prompt injection, đầu ra mô hình chưa kiểm duyệt và rò rỉ dữ liệu nhạy cảm qua ngữ cảnh hoặc telemetry.

Skill này thiết lập quy trình mô hình hóa mối đe dọa (Threat Modeling STRIDE), hệ thống ranh giới 3 tầng (Luôn làm - Hỏi trước - Tuyệt đối cấm) và các chốt kiểm soát kỹ thuật cụ thể tại biên hệ thống.

Nguyên lý then chốt: xem mọi dữ liệu từ bên ngoài (người dùng, API, DOM, file cấu hình ngoài, đầu ra LLM) là không tin cậy, bảo vệ tuyệt đối secret và kiểm tra quyền truy cập ở mọi thao tác.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Xây dựng luồng đăng nhập, phân quyền, xử lý dữ liệu cá nhân (PII), thanh toán hoặc tải file lên (upload).
  - Tạo API endpoint, form nhập liệu, webhook, server-side fetch URL (nguy cơ SSRF) hoặc thao tác xóa/ghi đè tệp từ đường dẫn động.
  - Đánh giá dependency mới hoặc xử lý kết quả quét lỗ hổng (`pip-audit`, `npm audit`, `osv-scanner`), hoặc tích hợp tính năng gọi LLM/RAG.
- **Điều kiện tiên quyết:**
  - Đã xác định luồng dữ liệu và các ranh giới giao tiếp trong `DESIGN.md`.

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Thiết kế tính năng hoặc mã nguồn xử lý input/auth/file/dependency | Mô hình đe dọa ngắn (Trust Boundaries, Assets, STRIDE, Abuse Cases) |
| Kết quả quét dependency hoặc audit log | Mã nguồn đã gia cố tại biên + kiểm thử lạm dụng (abuse tests) |

## 4. Quy trình chi tiết

### Bước 1: Mô hình hóa Mối đe dọa Trước khi Code (Threat Model First)
Dành 5 phút xác định 4 yếu tố: (1) Các ranh giới tin cậy (HTTP request, upload, webhook, biến môi trường/tham số từ tiến trình khác, đầu ra LLM — mức tin cậy phụ thuộc vào ai tạo ra giá trị đó); (2) Tài sản cần bảo vệ (credentials, PII, quyền admin, dữ liệu thanh toán); (3) Lưới STRIDE nhanh (Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege); (4) Viết ngay ít nhất một kịch bản lạm dụng (abuse case) thành bài test đầu tiên.

### Bước 2: Gia cố Biên Input, Truy vấn, XSS & Kiểm soát Truy cập
Validate mọi input tại biên bằng schema chặt (kiểu dữ liệu, độ dài, enum, format) và từ chối bằng HTTP 422. Tham số hóa toàn bộ truy vấn DB (tuyệt đối không nối chuỗi SQL/Shell); mã hóa output chống XSS (tránh `eval()`, `innerHTML` với dữ liệu ngoài). Kiểm tra **authorization** (quyền sở hữu tài nguyên cụ thể — chống IDOR) ở mọi endpoint được bảo vệ, không chỉ kiểm tra đã đăng nhập.

### Bước 3: Bảo vệ Secret, Phản hồi Lỗi & Đường dẫn Tệp Tin
Tuyệt đối không hard-code token, mật khẩu hay đẩy `.env` lên Git; luôn dùng `--redact` khi quét secret để không in giá trị secret vào log hay transcript. Không trả stack trace hoặc cấu trúc lỗi nội bộ ra phản hồi người dùng và không ghi PII/password vào log. Trước mọi thao tác xóa/ghi đè file từ đường dẫn động: phân giải symlink, xác nhận đường dẫn nằm sâu ít nhất 1 cấp dưới thư mục gốc cho phép (allowlisted root) và kiểm tra quyền sở hữu trước khi thao tác; từ chối thẳng nếu sai, không rơi về đường dẫn mặc định.

### Bước 4: Chống SSRF, Upload An toàn & Bảo mật AI / LLM
Với URL do người dùng cung cấp: chỉ cho phép scheme/host trong danh sách duyệt, phân giải mọi bản ghi DNS để chặn địa chỉ nội bộ/loopback/link-local (`169.254.169.254`) cho cả IPv4/IPv6 và tắt redirect tự động. Với upload: kiểm tra magic bytes, giới hạn dung lượng và allowlist MIME type. Với tính năng LLM/RAG: xem đầu ra LLM là input không tin cậy (không đưa thẳng vào SQL/shell/DOM/`eval`), không nhét secret hay dữ liệu tenant khác vào context window, phân tách quyền truy vấn RAG theo từng tenant và giới hạn token/rate limit. Tham khảo thêm các mẫu chi tiết tại `references/hardening-patterns.md` (nếu có).

### Bước 5: Kiểm toán Chuỗi Cung ứng (Dependencies) & Quyền Riêng tư
Chạy audit gốc theo lockfile (`pip-audit`, `npm audit`, `osv-scanner`) trước khi phát hành; đánh giá các lỗi High/Critical theo khả năng chạm tới đường chạy thực tế (reachability) thay vì chạy lệnh force upgrade mù quáng làm vỡ hệ thống; cảnh giác typosquatting và install scripts khi thêm thư viện mới. Với dữ liệu cá nhân (PII): phân loại dữ liệu, chỉ thu thập theo mục đích rõ ràng, đặt thời hạn lưu trữ (TTL) và hỗ trợ luồng xóa/xuất dữ liệu đồng bộ cả backup/cache/analytics.

### Bước 6: Hỏi Ý kiến Người dùng Trước Các Thay đổi Nhạy cảm
Luôn xin xác nhận trước khi: thêm hoặc sửa luồng auth/authorization, lưu loại dữ liệu nhạy cảm mới, thay đổi CORS, thêm handler upload, nới rate limit hoặc nâng quyền hệ thống.

## 5. Deliverables

- Bản phân tích ranh giới tin cậy và kịch bản lạm dụng cho tính năng nhạy cảm.
- Mã nguồn kiểm soát chặt input, phân quyền, secret, upload, SSRF và đầu ra AI.
- Test kiểm chứng phân quyền, từ chối input xấu và báo cáo dependency audit sạch.

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| `api-and-interface-design`, `spec-driven-development` | `code-review-and-quality`, `observability-and-instrumentation`, `shipping-and-launch` |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Chỉ kiểm tra định dạng trên frontend:** Tin tưởng validation từ trình duyệt mà bỏ qua kiểm tra lại ở server. Phòng tránh: validate bằng schema ở biên backend.
- **Lộ secret vào log hoặc Git:** In biến môi trường khi debug hoặc lỡ commit `.env`. Phòng tránh: rà `git diff --staged` và tắt log payload thô.
- **Tin vào system prompt để chặn người dùng:** Cho rằng dặn LLM "đừng lộ bí mật" là đủ bảo mật. Phòng tránh: thực thi kiểm tra quyền và lọc dữ liệu hoàn toàn bằng code ngoài LLM.

## 8. Definition of Done

- [ ] Toàn bộ input ngoài (kể cả đầu ra AI/LLM) đều được validate và sanitize tại biên.
- [ ] Không có secret, password hoặc PII nhạy cảm trong code, lịch sử Git hay log.
- [ ] Đã kiểm tra phân quyền trên từng tài nguyên và thiết lập rate limit ở endpoint xác thực.
- [ ] Dependency audit đối với lockfile không còn lỗ hổng Critical/High chưa xử lý.

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"Đây chỉ là công cụ nội bộ hoặc prototype, chưa cần bảo mật kỹ"* -> **Bác bỏ:** Công cụ nội bộ và prototype thường trở thành mục tiêu dễ tấn công nhất hoặc đi thẳng lên production mà không kịp gia cố lại.
- [X] *"Thư viện/framework tự lo hết bảo mật rồi"* -> **Bác bỏ:** Framework chỉ cung cấp công cụ; cấu hình sai CORS, thiếu check IDOR hay nối chuỗi SQL vẫn gây lỗ hổng nghiêm trọng.
- [X] *"Đầu ra của AI chỉ là text thôi mà"* -> **Bác bỏ:** Chuỗi text từ AI có thể chứa câu lệnh SQL, thẻ script XSS hoặc đường dẫn độc hại nếu truyền thẳng vào sink.
