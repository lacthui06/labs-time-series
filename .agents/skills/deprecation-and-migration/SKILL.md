---
name: deprecation-and-migration
description: Quản lý quá trình ngừng hỗ trợ (deprecation), chuyển đổi người dùng sang hệ thống/API mới, dọn bỏ zombie code và thực hiện database schema migration không gián đoạn theo mô hình Expand-Migrate-Contract.
---

# deprecation-and-migration

## 1. Tổng quan

Mỗi dòng code cũ tồn tại đều mang theo chi phí bảo trì, kiểm thử, vá lỗ hổng bảo mật và gánh nặng nhận thức cho mọi người làm việc xung quanh. Đa số hệ thống giỏi xây dựng tính năng mới nhưng rất kém trong việc dọn bỏ hệ thống cũ một cách an toàn, dẫn đến hai hệ thống chạy song song hoặc dữ liệu bị đứt gãy khi sửa schema đột ngột.

Skill này cung cấp quy trình đánh giá quyết định loại bỏ code cũ, các mẫu chuyển đổi an toàn (Strangler Pattern, Adapter Pattern, Feature Flag Migration) và kỷ luật tuyệt đối cho Database Schema Migration theo 3 pha **Expand -> Migrate -> Contract** để không gây downtime.

Nguyên lý then chốt: không bao giờ xóa bỏ giao diện cũ khi chưa có hệ thống thay thế đã kiểm chứng, và không bao giờ đổi tên hoặc xóa cột database trực tiếp trong cùng một lượt triển khai với code mới.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Cần thay thế một API, module, mô hình ML hoặc thư viện cũ bằng phiên bản mới.
  - Cần đổi tên, thay đổi kiểu dữ liệu hoặc xóa cột/bảng trong cơ sở dữ liệu production.
  - Phát hiện "zombie code" (không người bảo trì, test hỏng nhưng vẫn có nơi phụ thuộc) hoặc hai bản cài đặt trùng lặp.
- **Điều kiện tiên quyết:**
  - Có danh sách các thành phần/consumer đang phụ thuộc vào hệ thống hoặc schema cũ.

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Hệ thống/API/Schema cũ và danh sách đối tượng đang phụ thuộc | Kế hoạch chuyển đổi từng bước (Strangler / Adapter / Expand-Migrate-Contract) |
| Hệ thống thay thế đã kiểm chứng | Thông báo deprecation, công cụ hỗ trợ migrate và script `down` đã test |
| | Mã nguồn sạch sau pha Contract đã xóa hoàn toàn tàn dư cũ |

## 4. Quy trình chi tiết

### Bước 1: Thẩm định Quyết định Ngừng Hỗ trợ
Trả lời 5 câu hỏi trước khi bắt đầu: (1) Hệ thống cũ còn giá trị duy nhất nào không; (2) Có bao nhiêu consumer đang phụ thuộc; (3) Bản thay thế đã hoạt động ổn định và bao phủ đủ ca sử dụng cốt lõi chưa (tuyệt đối không tuyên bố xóa khi chưa có thay thế); (4) Chi phí chuyển đổi cho từng consumer; (5) Chi phí bảo trì/rủi ro bảo mật nếu giữ lại. Mặc định chọn Advisory Deprecation (cảnh báo kèm tài liệu); chỉ dùng Compulsory (có hạn chót cứng) khi có rủi ro bảo mật hoặc chi phí vận hành quá lớn, và người sở hữu hạ tầng phải chịu trách nhiệm hỗ trợ migrate cho consumer.

### Bước 2: Chuyển đổi Hệ thống / API Theo Từng Bước
Xây dựng và kiểm chứng bản thay thế trong thực tế trước. Sau đó công bố thông báo rõ ngày deprecated, bản thay thế, lý do và hướng dẫn từng bước. Áp dụng mẫu phù hợp: **Strangler Pattern** (điều hướng dần lưu lượng từ 0% -> 10% -> 50% -> 100% sang hệ mới rồi mới xóa hệ cũ), **Adapter Pattern** (bọc giao diện cũ gọi ngầm sang lõi mới trong giai đoạn quá độ), hoặc **Feature Flag** để chuyển dần từng nhóm người dùng.

### Bước 3: Thực hiện Database Schema Migration Theo Expand -> Migrate -> Contract
Dữ liệu không thể hoàn tác đơn giản bằng `git revert`. Trong cửa sổ rollout, cả code cũ và code mới cùng chạy song song; nếu đổi tên hay xóa cột trực tiếp tại chỗ, một trong hai phiên bản code sẽ crash. Bắt buộc tách thành các deploy độc lập: (1) **Expand**: thêm cột/bảng/index mới ở dạng nullable hoặc non-blocking (`CREATE INDEX CONCURRENTLY`), deploy an toàn; (2) **Dual-write & Backfill**: app ghi song song cả cột cũ và cột mới, sau đó chạy script backfill theo từng lô nhỏ có giới hạn tốc độ (throttle) để không khóa bảng; (3) **Switch reads**: chuyển app sang đọc cột mới trong khi vẫn ghi cả hai để sẵn sàng rollback nếu lỗi; (4) **Contract**: chỉ sau khi không còn dòng code nào đọc/ghi cột cũ, tạo một lượt deploy tách biệt để dừng ghi và xóa cột cũ. Mọi migration bắt buộc phải viết và chạy thử cả đường `down` (rollback) trước khi merge.

### Bước 4: Dọn dẹp Triệt để Sau Khi Chuyển đổi Hoàn tất
Xác nhận lưu lượng về hệ thống cũ bằng 0 qua metrics/logs, sau đó xóa toàn bộ mã nguồn cũ, test cũ, cấu hình cũ và thông báo deprecation đã hết nhiệm vụ. Lập kế hoạch dọn bỏ ngay từ lúc thiết kế tính năng mới (tối giản bề mặt public API).

## 5. Deliverables

- Tài liệu hướng dẫn migrate (Migration Guide) kèm thông báo deprecation rõ ràng.
- Các bước migration tách pha (Expand -> Backfill -> Contract) đều có `down` path đã chạy thử.
- Diff sạch khi gỡ bỏ hoàn toàn hệ thống cũ sau khi lượng dùng bằng 0.

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| `api-and-interface-design`, `code-review-and-quality` | `incremental-implementation`, `shipping-and-launch`, `documentation-and-adrs` |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Đổi tên hoặc xóa cột DB trong cùng một deploy với code mới:** Làm sập các tiến trình cũ đang chạy trong lúc rolling update. Phòng tránh: tuân thủ Expand-Migrate-Contract ở Bước 3.
- **Backfill hàng triệu dòng trong 1 transaction:** Khóa cứng toàn bộ bảng gây gián đoạn dịch vụ. Phòng tránh: cập nhật theo từng lô nhỏ ngoài đường nóng (hot path).
- **Xóa hoặc ngừng hỗ trợ khi chưa kiểm chứng bản thay thế:** Đẩy người dùng vào ngõ cụt. Phòng tránh: chứng minh bản thay thế trước ở Bước 1-2.

## 8. Definition of Done

- [ ] Bản thay thế đã chạy ổn định và phủ đủ các ca sử dụng quan trọng của bản cũ.
- [ ] Mọi thay đổi schema thực hiện theo từng pha cộng thêm (additive first, destructive last and alone) và có `down` script đã test.
- [ ] Đã xác nhận lượng sử dụng thành phần cũ bằng 0 trước khi xóa code/cột cũ.
- [ ] Đã dọn sạch test, cấu hình và tài liệu của thành phần cũ.

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"Đổi tên cột có một dòng, chạy nhanh rồi deploy luôn là xong"* -> **Bác bỏ:** Trong lúc triển khai, phiên bản code cũ vẫn truy vấn cột cũ và gây lỗi toàn bộ hệ thống; luôn mở rộng cột mới trước rồi mới thu gọn sau.
- [X] *"Cứ giữ song song cả hai bản cũ và mới cho an toàn vĩnh viễn"* -> **Bác bỏ:** Duy trì hai bản nhân đôi chi phí test, vá lỗi và làm rối kiến trúc.
- [X] *"Chắc không cần viết script rollback migration đâu"* -> **Bác bỏ:** Một migration không có đường lùi đã kiểm thử sẽ biến mọi sự cố sau deploy thành tình huống không thể cứu nhanh.
