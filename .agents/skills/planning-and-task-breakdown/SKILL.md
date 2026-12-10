---
name: planning-and-task-breakdown
description: Phân rã đặc tả kỹ thuật từ DEFINE.md và DESIGN.md thành danh sách task nguyên tử theo thứ tự phụ thuộc rõ ràng, hợp đồng I/O tường minh và tiêu chí nghiệm thu kiểm chứng được.
---

# planning-and-task-breakdown

## 1. Tổng quan

Một tính năng lớn hoặc pipeline hoàn chỉnh không thể kiểm thử hay kiểm soát nếu thực hiện gộp một lần. Nếu phân rã quá thô, lỗi phát sinh khó cô lập nguyên nhân; nếu xếp sai thứ tự phụ thuộc (ví dụ huấn luyện mô hình trước khi khóa split và kiểm tra rò rỉ dữ liệu, hoặc làm UI trước khi chốt hợp đồng API), dự án phải quay lại sửa hàng loạt.

Skill này chuyển hóa đặc tả trong `DEFINE.md`, `DESIGN.md` và Section 1 của `walkthrough.md` thành kế hoạch triển khai gồm các bước nguyên tử (vertical slice cho SWE hoặc 6 giai đoạn chuẩn cho DS/AI), ghi nhận vào `plan-progress.status.md` và cập nhật bảng Roadmap.

Nguyên lý then chốt: mỗi task trước khi bắt đầu phải có đầu vào, đầu ra, thứ tự phụ thuộc và tiêu chí nghiệm thu đo lường được.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Ngay sau khi hoàn tất `spec-driven-development` và `constraint-driven-development`.
  - Trước khi tạo hoặc mở rộng các module mới trong `src/`.
  - Khi một yêu cầu chạm nhiều file và cần chia nhỏ thành các chặng kiểm chứng được.
- **Điều kiện tiên quyết:**
  - Đã có `DEFINE.md`, `DESIGN.md` và Section 1 trong `walkthrough.md`.

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Đặc tả yêu cầu và kiến trúc hệ thống | Danh sách Milestones / Tasks nguyên tử sắp xếp theo đồ thị phụ thuộc |
| Ngưỡng chất lượng từ `CONSTRAINTS.md` | Ranh giới module cần tạo trong `src/` và hợp đồng kiểm thử tương ứng |
| | Cập nhật lộ trình trong `plan-progress.status.md` |

## 4. Quy trình chi tiết

### Bước 1: Chọn Khung Phân rã Theo Bản chất Dự án
Với DS/ML/DL, chia theo 6 giai đoạn chuẩn phụ thuộc một chiều: (1) Nạp dữ liệu, validation và khóa split; (2) EDA trên train, tiền xử lý và kỹ nghệ đặc trưng (chỉ fit trên train); (3) Mô hình baseline và thước đo đánh giá; (4) Mô hình lõi, sanity overfit và tuning; (5) Đánh giá trên holdout test và phân tích lát cắt lỗi; (6) Đóng gói module sạch, API/UI và tái lập. Với SWE/Web/API, ưu tiên chia theo các lát cắt dọc (Vertical Slices) đi xuyên từ dữ liệu/schema -> nghiệp vụ -> API/UI -> test cho từng luồng người dùng, ưu tiên lát cắt rủi ro cao nhất trước.

### Bước 2: Phân rã Thành Task Nguyên tử
Mỗi task chỉ đảm nhiệm một thay đổi logic độc lập (quy mô lý tưởng khoảng 100-300 dòng code kèm test), không trộn refactor kiến trúc với thêm tính năng mới. Ghi rõ các file chịu tác động để tránh xung đột khi làm song song.

### Bước 3: Định nghĩa Hợp đồng I/O & Luật Chống Rò rỉ cho Từng Task
Ghi rõ kiểu dữ liệu, shape tensor hoặc Pydantic/TypeScript schema tại ranh giới từng module. Với task tiền xử lý dữ liệu, gắn bắt buộc điều kiện kiểm chứng fit-on-train và không tràn ranh giới split.

### Bước 4: Gắn Thứ tự Phụ thuộc và Tiêu chí Nghiệm thu
Xác định task nào chặn task nào; tuyệt đối không chuyển sang giai đoạn sau khi tiêu chí của giai đoạn trước chưa pass (ví dụ chưa pass test validation & split thì chưa chạy EDA hoặc training). Mỗi task phải gắn lệnh kiểm chứng cụ thể (ví dụ `pytest tests/test_splitting.py -q`).

### Bước 5: Lưu Vết Kế hoạch vào `plan-progress.status.md`
Phân tách rõ mục Đã chốt (`Confirmed`), Đề xuất chờ duyệt (`Proposed`) và Còn mở (`TBD`). Chỉ bắt đầu triển khai các hạng mục trong phạm vi đã được duyệt.

## 5. Deliverables

- Bảng phân rã Milestones / Tasks với thứ tự phụ thuộc rõ ràng trong `plan-progress.status.md`.
- Danh sách module cần tạo hoặc chỉnh sửa trong `src/` và `tests/`.
- Tiêu chí nghiệm thu kiểm chứng được cho từng task.

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| `spec-driven-development`, `constraint-driven-development` | `incremental-implementation`, `test-driven-development`, `source-driven-development`, `environment-and-reproducibility` |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Task quá lớn không thể kiểm thử riêng:** Gộp toàn bộ pipeline hoặc cả ứng dụng vào một task duy nhất. Phòng tránh: chia nhỏ đến mức mỗi task có 1 bộ test nghiệm thu riêng.
- **Đánh dấu hoàn thành khi mới viết xong code:** Chưa chạy kiểm chứng thực tế hoặc bỏ qua bước test dữ liệu thật. Phòng tránh: chỉ đóng task sau khi lệnh kiểm chứng pass.
- **Trộn Đề xuất thành Đã chốt:** Tự suy diễn phương án `Proposed` là quyết định chính thức. Phòng tránh: giữ tách biệt bảng `Confirmed` và `Proposed` trong `plan-progress.status.md`.

## 8. Definition of Done

- [ ] Toàn bộ spec đã được phân rã thành các task nguyên tử có thứ tự phụ thuộc rõ ràng.
- [ ] Mỗi task có hợp đồng I/O, danh sách file tác động và tiêu chí nghiệm thu đo được.
- [ ] Ràng buộc chống rò rỉ dữ liệu hoặc an toàn biên đã được gắn vào đúng task tiền xử lý/nhập liệu.
- [ ] Đã cập nhật `plan-progress.status.md` trước khi bắt đầu code.

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"Cứ vừa code vừa chia việc trong đầu cho nhanh"* -> **Bác bỏ:** Thiếu phân rã trước dễ dẫn đến phụ thuộc vòng, trùng lặp code giữa các module và bỏ sót test ranh giới.
- [X] *"Gộp tiền xử lý và huấn luyện vào một task cho tiện chạy thử"* -> **Bác bỏ:** Trộn lẫn hai tầng làm mờ ranh giới rò rỉ dữ liệu và khiến lỗi rất khó khoanh vùng.
- [X] *"Tiêu chí nghiệm thu là code chạy không lỗi"* -> **Bác bỏ:** Code chạy không văng exception vẫn có thể sai logic toán học hoặc sai hợp đồng API; phải có assertion cụ thể.
