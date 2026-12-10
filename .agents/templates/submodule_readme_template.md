# <Tên Mô-đun / Submodule>

## 1. Thông tin chung
- **Tác giả:** <AUTHOR>
- **Ngày cập nhật:** <YYYY-MM-DD>
- **Vị trí thư mục:** `src/<ten-phan-he>`

## 2. Mục đích & Hợp đồng Giao tiếp
- Giải quyết bài toán gì trong kiến trúc tổng thể (`DESIGN.md`)?
- **Input Contract:** Kiểu dữ liệu, schema bắt buộc, shape tensor (ví dụ `(B, L, F)`), ràng buộc bất biến.
- **Output Contract:** Cấu trúc dữ liệu, kiểu trả về hoặc artifact sinh ra.

## 3. Cấu trúc Thành phần & Cơ chế Hoạt động
| Thành phần / Tệp | Điểm gọi chính | Vai trò |
|---|---|---|
| `<file.py>` | `<func_or_class>` | <Mô tả trách nhiệm> |

- **Cơ chế xử lý:** Giải thích luồng dữ liệu, công thức hoặc quy tắc chống rò rỉ bên trong bằng ngôn ngữ kỹ thuật rõ ràng.

## 4. Thảo luận Kỹ thuật & Quyết định Thiết kế
*(Nguyên tắc: ghi nhận lý do lựa chọn giải thuật, đánh đổi kỹ thuật và ranh giới phụ thuộc. Không đưa bảng kết quả thực nghiệm vào đây — kết quả thực đo thuộc về `walkthrough.md`.)*

- **Lý do lựa chọn (Design Rationale):** ...
- **Đánh đổi kỹ thuật (Trade-offs):** Độ chính xác so với tốc độ, RAM/VRAM và độ phức tạp mã nguồn.
- **Giả định & Ràng buộc:** ...
- **Hướng mở rộng:** ...
