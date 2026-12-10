---
name: incremental-implementation
description: Triển khai các thay đổi nhiều file hoặc tính năng phức tạp theo từng lát cắt dọc nhỏ có thể kiểm thử và kiểm chứng ngay, giữ codebase luôn ở trạng thái biên dịch và test xanh sau mỗi bước.
---

# incremental-implementation

## 1. Tổng quan

Viết hàng trăm hoặc hàng nghìn dòng code cùng lúc qua nhiều tầng rồi mới chạy thử là nguyên nhân khiến việc gỡ lỗi mất kiểm soát: khi thất bại xảy ra, rất khó xác định lỗi nằm ở lát cắt nào. Ngược lại, triển khai tăng dần theo lát cắt dọc mỏng (vertical slice) buộc mỗi phần nhỏ phải chạy được và pass test trước khi mở rộng sang phần tiếp theo.

Skill này áp đặt kỷ luật xây dựng theo vòng lặp: Triển khai tối thiểu -> Kiểm thử -> Xác nhận -> Lưu mốc tiến độ (commit nếu được phép) -> Chuyển lát cắt kế tiếp. Nó giữ chặt sự tối giản và phạm vi công việc để không tạo abstraction dư thừa hay chạm vào file ngoài phạm vi.

Nguyên lý then chốt: sau mỗi lát cắt nhỏ, hệ thống luôn phải chạy được và giữ toàn bộ bộ test trước đó ở trạng thái xanh.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Triển khai thay đổi chạm từ 2 file trở lên hoặc thực hiện một task trong kế hoạch.
  - Chuẩn bị viết quá 100 dòng code mới mà chưa có bước chạy kiểm thử trung gian.
  - Refactor hoặc đưa tính năng mới vào hệ thống đang chạy qua feature flag.
- **Điều kiện tiên quyết:**
  - Đã có task rõ ràng từ `planning-and-task-breakdown` và hợp đồng từ `spec-driven-development`.

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Task hoặc lát cắt dọc cần xây dựng | Lát cắt mã nguồn tối giản, đầy đủ test và pass sạch |
| Codebase đang ở trạng thái xanh hiện tại | Trạng thái repo luôn build/test được sau mỗi bước |

## 4. Quy trình chi tiết

### Bước 1: Chọn Chiến lược Cắt Lát phù hợp
Ưu tiên Cắt lát dọc (Vertical Slice: đi trọn một luồng đơn giản từ dữ liệu/schema -> xử lý -> đầu ra -> test rồi mới thêm luồng tiếp theo). Khi frontend và backend cần làm song song, dùng Cắt lát theo Hợp đồng (Contract-First: chốt interface/schema trước, tách test giả lập rồi tích hợp). Khi tồn tại điểm rủi ro kỹ thuật cao (ví dụ streaming, GPU OOM, đồng bộ API ngoài), dùng Cắt lát ưu tiên Rủi ro (Risk-First) để kiểm chứng phần khó trước.

### Bước 2: Triển khai Theo Quy tắc Tối giản (Rule 0)
Luôn viết giải pháp đơn giản, dễ đọc và hiển nhiên đúng nhất cho lát cắt hiện tại. Không tạo factory trừu tượng, event bus hay tham số cấu hình cho yêu cầu giả định trong tương lai chưa tồn tại (chỉ tổng quát hóa khi gặp ca sử dụng thứ ba). Giữ mặc định an toàn (opt-in cho hành vi rủi ro) và dễ hoàn tác (tách riêng bước xóa code cũ với bước thêm code mới).

### Bước 3: Giữ Kỷ luật Phạm vi (Scope Discipline)
Chỉ sửa đúng những file và hàm thuộc lát cắt đang làm. Tuyệt đối không tiện tay format lại file khác, không xóa comment chưa hiểu hết, không thêm tính năng phụ ngoài spec. Nếu phát hiện điểm cần cải thiện ở chỗ khác, ghi chú lại để hỏi hoặc tách thành task riêng.

### Bước 4: Kiểm chứng Ngay Sau Mỗi Lát cắt
Chạy lệnh test, type check và lint liên quan ngay sau khi xong lát cắt (không chạy lặp lại cùng một lệnh nếu code không hề thay đổi từ lần pass trước). Với tính năng chưa sẵn sàng cho người dùng cuối nhưng cần tích hợp sớm, bọc sau feature flag có chủ sở hữu và ngày dọn dẹp rõ ràng.

### Bước 5: Lưu Mốc An toàn và Chuyển Lát cắt Tiếp theo
Khi lát cắt đã xanh, cập nhật tiến độ (hoặc commit nguyên tử theo quy chuẩn dự án nếu đang ở luồng cho phép) rồi mới mở rộng sang lát cắt kế tiếp.

## 5. Deliverables

- Các lát cắt code gọn, dễ đọc, có ranh giới module một chiều đúng `DESIGN.md`.
- Bộ test đi kèm cho từng lát cắt vừa thêm và toàn bộ test cũ vẫn xanh.
- Ghi chú các điểm ngoài phạm vi phát hiện được (nếu có) mà không tự ý sửa.

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| `planning-and-task-breakdown`, `source-driven-development` | `test-driven-development`, `code-review-and-quality`, `observability-and-instrumentation`, `version-control-and-artifacts` |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Code một lèo hàng trăm dòng rồi mới test:** Khi lỗi xảy ra không biết sai ở tầng nào. Phòng tránh: kiểm chứng sau mỗi lát cắt dưới ~100-150 dòng.
- **Trừu tượng hóa quá sớm (Premature Abstraction):** Viết khung generic phức tạp khi mới có 1-2 trường hợp. Phòng tránh: giữ hàm thẳng, dễ đọc ở lát cắt đầu.
- **Sửa lan sang code không liên quan:** Tạo diff bẩn, khó review và dễ gây hồi quy ngoài ý muốn. Phòng tránh: giữ kỷ luật phạm vi ở Bước 3.

## 8. Definition of Done

- [ ] Mỗi lát cắt đều đã được kiểm chứng hoạt động và pass toàn bộ test suite.
- [ ] Không có thay đổi thừa ngoài phạm vi yêu cầu của task.
- [ ] Không tồn tại abstraction phức tạp chưa cần thiết.
- [ ] Hệ thống giữ trạng thái sạch, có thể chạy và hoàn tác an toàn sau từng bước.

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"Viết xong hết cả cụm rồi chạy test một thể cho tiết kiệm thời gian"* -> **Bác bỏ:** Lỗi tích tụ qua nhiều tầng sẽ tốn thời gian gỡ gấp nhiều lần so với test từng lát cắt.
- [X] *"Thiết kế sẵn kiến trúc tổng quát phòng sau này mở rộng"* -> **Bác bỏ:** Yêu cầu tương lai thường thay đổi; abstraction sai khiến code khó bảo trì hơn là viết lại khi thực sự cần.
- [X] *"Tiện tay dọn luôn đoạn code cũ bên cạnh cho sạch"* -> **Bác bỏ:** Trộn sửa đổi ngoài phạm vi làm tăng rủi ro hồi quy và làm mờ lịch sử thay đổi.
