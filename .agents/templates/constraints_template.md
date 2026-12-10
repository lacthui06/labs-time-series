# Constraints — Hợp đồng Chất lượng Dự án `<PROJECT_NAME>`

Cập nhật lần cuối: <YYYY-MM-DD> | Chủ sở hữu: <AUTHOR>

Tài liệu này khóa chuẩn chất lượng bằng số liệu và lệnh kiểm chứng cụ thể. Agent phải đọc file này trước khi viết code và tuyệt đối không nới lỏng ngưỡng để ép build/test xanh.

---

## 1. Floor (Bắt buộc luôn giữ, không cần cấu hình phức tạp)

- Không thêm comment tắt cảnh báo mới (`# noqa`, `# type: ignore`, `@ts-ignore`, `eslint-disable`, `biome-ignore`, `nosemgrep`, `gitleaks:allow`) khi không có lý do ngoại lệ được duyệt.
- Không để lại stub chưa cài đặt (`NotImplementedError`, `TODO` chặn luồng, khối `catch {}` rỗng nuốt lỗi).
- Không thêm `@pytest.mark.skip`, `.skip` hoặc xóa assertion ra khỏi test có sẵn chỉ để pass CI.
- Không hard-code secret, API key, mật khẩu hoặc đường dẫn user OS cá nhân vào source code / published outputs.
- Không dùng emoji hoặc icon đồ họa trong code, log, docstring, comment, markdown và notebook.
- Không tự sửa giảm ngưỡng trong `CONSTRAINTS.md` trong cùng commit/PR thay đổi tính năng.

---

## 2. Enforced with Numbers (Kiểm chứng bằng Lệnh Thực tế)

*(Chỉ giữ lại và kích hoạt các dòng có công cụ đã cài trong dự án; xóa hoặc chuyển sang mục "Measured" nếu chưa cài công cụ.)*

| Chiều chất lượng | Quy tắc | Lệnh kiểm tra (`Checked by`) | Thời điểm chạy |
|---|---|---|---|
| Unit & Contract Tests | Toàn bộ test pass 100% | `pytest tests/ -q` | Cuối mỗi task, CI |
| Sanity Overfit (nếu có DL) | 1 mini-batch giảm loss sát 0 | `pytest tests/ -k sanity` | Trước train lớn / Kaggle |
| Anti-Leakage Gate (nếu có ML/DL) | 0 rò rỉ biên & fit-on-train | `pytest tests/ -k leakage` | Mọi thay đổi `datasets/` |
| Lint / Format (nếu cài ruff/eslint) | 0 lỗi từ cấu hình chuẩn | `ruff check .` (hoặc `npm run lint`) | Sau mỗi edit |
| Types (nếu cài mypy/tsc) | 0 lỗi kiểu dữ liệu | `mypy src/` (hoặc `tsc --noEmit`) | Cuối mỗi task, CI |
| Security Audit | 0 lỗ hổng Critical/High chưa xử lý | `pip-audit` (hoặc `npm audit`) | Trước khi release |

---

## 3. Measured, Not Yet Enforced (Ratchets — Không để tụt lùi)

| Chỉ số | Mức đo hiện tại | Hướng bắt buộc | Ghi chú |
|---|---|---|---|
| Test coverage (`src/`) | <XX.X%> | Không được giảm | Cập nhật khi tăng lên |
| Latency / Bundle size (nếu có) | `<measured>` | Không được vượt ngưỡng | Đo trên cấu hình chuẩn |

---

## 4. Exceptions (Ngoại lệ Có Hạn định — tối đa 90 ngày)

| ID | Quy tắc ngoại lệ | Đường dẫn | Lý do | Người chịu trách nhiệm | Ngày hết hạn |
|---|---|---|---|---|---|
| *(Trống)* | | | | | |
