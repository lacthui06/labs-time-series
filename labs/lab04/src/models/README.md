# Phân hệ Kiến trúc Mô hình L2 (`src/models/`)

## 1. Thông tin chung
- **Vị trí thư mục:** `src/models/`
- **Tầng kiến trúc:** `L2 Modeling` (phụ thuộc vào `src/utils/`, nhận cấu hình từ `config/`).

## 2. Mục đích & Hợp đồng Giao tiếp
- Cài đặt mô hình baseline tối thiểu (mốc neo bắt buộc) và các kiến trúc lõi (hoặc domain entities đối với dự án SWE).
- **Input Contract:** Tensor đầu vào chuẩn hợp đồng (ví dụ `(B, C, H, W)` cho ảnh, `(B, L, F)` cho chuỗi, `(B, SeqLen)` cho NLP).
- **Output Contract:** Tensor dự đoán/logits đúng shape `(B, NumClasses)` hoặc `(B, Horizon)` kèm docstring mô tả chiều.

## 3. Cấu trúc Thành phần Đề xuất
- `base.py`, `baselines.py`, `factory.py` và các file kiến trúc cụ thể.

## 4. Thảo luận Kỹ thuật & Quyết định Thiết kế
- **Design Rationale:** Dùng factory thống nhất để khởi tạo model từ `AppConfig`, đảm bảo kiểm tra shape và tổng tham số đồng nhất.
- **Ràng buộc:** Mỗi kiến trúc phải có kiểm thử forward/backward và 1-batch sanity overfit trong `tests/`.
