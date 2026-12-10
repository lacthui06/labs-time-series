# Plan & Progress Tracking — <PROJECT_NAME>

## 1. Mục đích và Quy trình

- File này theo dõi các quyết định (`Confirmed`, `Proposed`, `TBD`) và tiến độ các Milestone; không thay thế `DEFINE.md`, `DESIGN.md` hay `walkthrough.md`.
- Chỉ triển khai code trong phạm vi các hạng mục đã nằm ở bảng `Confirmed`.
- Mỗi cập nhật Milestone (xếp mới nhất lên trên) phải ghi rõ: phạm vi, lệnh kiểm chứng đã chạy, kết quả thực đo và các giới hạn chưa kiểm chứng.

---

## 2. Confirmed (Đã Chốt)

| ID | Quyết định | Tiến độ |
|---|---|---|
| C01 | Khởi tạo dự án theo cấu trúc `Project-Skeleton` (`DEFINE.md`, `DESIGN.md`, `CONSTRAINTS.md`, `walkthrough.md`) | Hoàn tất khung ban đầu |

---

## 3. Proposed — Chờ Duyệt

| ID | Đề xuất | Lý do / Giới hạn |
|---|---|---|
| P01 | <Đề xuất phương án kỹ thuật cần người dùng duyệt> | <Đánh đổi & rủi ro> |

---

## 4. TBD — Nội dung Cần Làm rõ

- <Danh sách câu hỏi hoặc thông số đang chờ xác nhận / đo đạc thực tế>

---

## 5. Nhật ký Milestone & Kiểm chứng (Mới nhất ở trên)

### Milestone M0 (Bootstrap & Environment) — <YYYY-MM-DD>
- **Phạm vi:** Khởi tạo cấu trúc thư mục, cấu hình và L0 `src/utils/`.
- **Kiểm chứng:** `pytest tests/ -q` -> `<kết quả thực tế sau khi chạy>`.
- **Giới hạn:** Chưa nạp dữ liệu thật / chưa chạy mô hình nghiệp vụ.
