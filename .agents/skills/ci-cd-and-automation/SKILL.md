---
name: ci-cd-and-automation
description: Tự động hóa pipeline kiểm tra chất lượng (lint, typecheck, test, floor-guard, security audit, build) và luồng triển khai liên tục (CI/CD) kèm vòng lặp phản hồi cho AI Agent.
---

# ci-cd-and-automation

## 1. Tổng quan

CI/CD là cơ chế cưỡng chế tự động cho toàn bộ các skill còn lại: mọi thay đổi dù nhỏ đến đâu cũng phải đi qua các chốt chặn khách quan trước khi hợp nhất vào nhánh chính. Bắt được lỗi ở bước lint hoặc unit test chỉ tốn vài phút; để lỗi lọt lên môi trường production tốn hàng giờ gỡ lỗi và mất dữ liệu.

Skill này thiết kế chuỗi cổng chất lượng Shift-Left (tĩnh -> test nhanh -> tích hợp -> bảo mật -> build), tách riêng bí mật CI khỏi môi trường thật, tối ưu thời gian chạy CI dưới 10 phút và thiết lập vòng phản hồi tự động giúp agent sửa lỗi ngay từ output CI thất bại.

Nguyên lý then chốt: không một cổng kiểm tra nào được bỏ qua hoặc tắt tạm; triển khai theo từng lô nhỏ có khả năng hoàn tác tự động luôn an toàn hơn gộp lớn.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Khởi tạo dự án mới cần dựng `.github/workflows/ci.yml` hoặc thêm kiểm thử tự động trên mỗi PR.
  - Cần tự động hóa kiểm tra `pytest`, `CONSTRAINTS.md` floor guard, linting, type check hoặc security audit.
  - Cần cấu hình preview deploy, staged rollout hoặc quy trình rollback tự động.
  - Pipeline CI chạy quá chậm hoặc vừa báo lỗi trên remote.
- **Điều kiện tiên quyết:**
  - Có bộ kiểm thử và lệnh kiểm tra chạy được ở local, xác định rõ các biến/bí mật cần thiết.

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Tech stack, lệnh test/lint/build và ngưỡng từ `CONSTRAINTS.md` | Cấu hình CI/CD hoàn chỉnh (`.github/workflows/ci.yml`, rollback workflow) |
| Quy trình phát hành mục tiêu | Quy trình bảo vệ nhánh chính, quản lý `.env.example` và tách secrets CI |

## 4. Quy trình chi tiết

### Bước 1: Thiết kế Chuỗi Cổng Chất lượng Theo Thứ tự Chi phí (Shift Left)
Sắp xếp các job từ nhanh đến chậm để báo lỗi sớm nhất: (1) Lint & Format Check; (2) Static Type Check (`mypy`, `tsc --noEmit`) và Floor Guard; (3) Unit Tests & Coverage; (4) Build / Package Check; (5) Integration Tests (kèm container DB test dùng password từ CI Secret nếu cần); (6) E2E / Browser Check (nếu là UI); (7) Dependency Security Audit (`pip-audit`, `npm audit`) và giới hạn kích thước bundle. Tuyệt đối không xóa test hay tắt rule linter để ép CI xanh.

### Bước 2: Tách bạch Môi trường & Bí mật Tự động hóa
Cam kết `.env.example` (chỉ chứa tên biến mẫu) và `.env.test` (không chứa secret thật) vào Git; giữ `.env` ở local. Lưu toàn bộ token triển khai và mật khẩu DB kiểm thử trong GitHub Secrets / Vault, tuyệt đối không dùng secret production trong pipeline kiểm thử CI.

### Bước 3: Tối ưu Thời gian Chạy CI Dưới 10 Phút
Khi pipeline vượt 10 phút, áp dụng theo thứ tự tác động: cache dependencies (pip cache / `node_modules`), tách lint / typecheck / test thành các job chạy song song, dùng path filter để bỏ qua các job không liên quan (ví dụ PR chỉ sửa docs), tách test E2E nặng sang lịch chạy định kỳ nếu cần.

### Bước 4: Thiết lập Chiến lược Phát hành & Rollback Tự động
Cấu hình preview deployment cho mỗi PR giao diện, tách việc deploy code với thời điểm bật tính năng bằng Feature Flags (kèm ngày dọn dẹp flag), và luôn dựng sẵn workflow rollback thủ công theo số phiên bản/tag để quay lui dưới 5 phút khi phát hiện lỗi sau phát hành. Bảo vệ nhánh `main` (bắt buộc status check xanh, cấm force-push).

### Bước 5: Thiết lập Vòng Phản hồi CI -> Agent
Khi CI thất bại, trích đúng thông báo lỗi (lint, type error, test failure hay build error) để đưa vào `debugging-and-error-recovery` xử lý và xác minh lại ở local trước khi push lại. Chỉ định rõ vai trò giữ CI xanh (Build Cop) để không tích tụ các PR hỏng dây chuyền.

## 5. Deliverables

- File workflow CI (`.github/workflows/ci.yml`) chạy trên mọi PR và push vào `main`.
- Cấu hình bảo vệ môi trường, `.env.example` và cơ chế rollback có thể kích hoạt ngay.
- Bằng chứng pipeline pass đầy đủ các gate trên thay đổi mới.

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| `constraint-driven-development`, `test-driven-development` | `shipping-and-launch`, `version-control-and-artifacts`, `debugging-and-error-recovery` |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Tắt hoặc bỏ qua test chập chờn (Flaky Test) trong CI:** Làm mất độ tin cậy của toàn bộ bộ kiểm tra. Phòng tránh: cô lập và sửa tận gốc nguyên nhân gây flaky.
- **Hard-code mật khẩu DB test trong file YAML:** Tạo thói quen rò rỉ thông tin cấu hình lên Git. Phòng tránh: luôn đọc qua Secrets Manager ở Bước 2.
- **Pipeline chậm 30 phút không tối ưu:** Khiến nhóm phát triển lách quy trình hoặc dồn commit lớn. Phòng tránh: song song hóa và cache ở Bước 3.

## 8. Definition of Done

- [ ] CI chạy tự động trên mọi PR và push vào nhánh chính với đủ các cổng lint, type, test, build và audit.
- [ ] Mọi bí mật nằm trong Secrets Manager, không có trong mã nguồn hay file YAML.
- [ ] Thời gian chạy bộ test chính nằm trong ngân sách mục tiêu (dưới 10 phút).
- [ ] Có quy trình rollback đã xác minh cho triển khai tự động.

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"Dự án mới bắt đầu, để sau này ổn định rồi mới gắn CI"* -> **Bác bỏ:** Dự án không có CI từ ngày đầu nhanh chóng tích tụ test gãy và phụ thuộc hỏng giữa các thành viên/agent.
- [X] *"Thay đổi nhỏ quá, bỏ qua bước chạy CI hoặc merge ép luôn"* -> **Bác bỏ:** Rất nhiều sự cố lớn xuất phát từ thay đổi một dòng cấu hình hoặc import sai; CI cho thay đổi nhỏ chạy rất nhanh.
- [X] *"Chạy lại job thấy pass rồi nên khỏi điều tra lỗi chập chờn"* -> **Bác bỏ:** Test chập chờn là dấu hiệu của race condition hoặc phụ thuộc thời gian sẽ sớm bùng phát ở production.
