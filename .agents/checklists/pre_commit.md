# Checklist — Trước khi Commit / Push lên Git

Cổng kiểm tra bắt buộc trước mỗi lần commit nhằm ngăn chặn lộ secret, phình repo vì artifact nặng, làm hỏng tính sạch của lịch sử Git và lệch đồng bộ tài liệu.

---

## 1. An toàn Bảo mật (Security)
- [ ] Không có API key, token, mật khẩu, hoặc thông tin nhạy cảm bị hard-code trong bất kỳ file nào.
- [ ] Không stage `.env`, `credentials.json`, `kaggle.json` hoặc file khóa riêng tư (`.pem`, `.key`).
- [ ] Mọi secret được đọc từ biến môi trường hoặc Secret Manager.
- [ ] Đã rà `git diff --staged` để loại trừ chuỗi giống token và đường dẫn nội bộ nhạy cảm (ví dụ đường dẫn user OS cá nhân).

## 2. Kỷ luật File nặng & Artifact Hygiene
- [ ] Không stage checkpoint/trọng số mô hình nặng (`*.pt`, `*.pth`, `*.ckpt`, `*.onnx`, `*.safetensors`, `*.bin`, `*.pkl`), trừ khi được whitelist tường minh cho deliverable nhẹ.
- [ ] Không stage dữ liệu thô hoặc bảng lớn (`*.csv`, `*.parquet`, `*.zip`, `*.h5`, `*.sqlite`, `*.db`), ngoại trừ bảng kết quả/summary nhỏ trong `outputs/published/`.
- [ ] Mọi artifact trong `outputs/published/` được xuất từ `run_id` chỉ định tường minh trong `config/publication.json` thông qua `scripts/publish_artifacts.py`, có `provenance.json` / checksums.
- [ ] `internal_changes.md`, raw console log và thư mục `outputs/runs/` không nằm trong staging.
- [ ] Người clone repo mới có thể đọc hiểu toàn bộ `walkthrough.md` và xem hình/bảng từ `outputs/published/` mà không cần chạy train lại.

## 3. Toàn vẹn Nội dung & Sàn Chất lượng (`CONSTRAINTS.md`)
- [ ] Không có emoji, icon hoặc ký tự phi chuẩn trong source code, log, markdown và notebook.
- [ ] Không có suppression comments mới (`# noqa`, `# type: ignore`, `@ts-ignore`, `eslint-disable`), stub chưa cài đặt hoặc test bị `.skip` / xóa assertion trái quy định trong `CONSTRAINTS.md`.
- [ ] Không có file nháp, scratch script sinh code đã dùng xong hoặc `__pycache__` trong staging.
- [ ] Các link tương đối trong tài liệu đều trỏ đúng tới file tồn tại.

## 4. Đồng bộ Tài liệu & Kiểm thử
- [ ] Đã chạy lại bộ kiểm thử (`pytest` / test suite) sau chỉnh sửa cuối cùng và tất cả pass.
- [ ] Nếu thay đổi yêu cầu/kiến trúc/kết quả: đã cập nhật đồng bộ `DEFINE.md`, `DESIGN.md`, `plan-progress.status.md` và `walkthrough.md`.
- [ ] Nếu có Jupyter Notebook: notebook đã chạy sạch có output inline (hoặc hỗ trợ chế độ view đọc published evidence) trước khi commit.

## 5. Xác nhận Cuối
- [ ] `git status` chỉ hiển thị đúng các file dự kiến.
- [ ] `git diff --staged --stat` đã được rà soát tổng quan.
- [ ] Commit message tuân theo quy ước (`feat:`, `fix:`, `refactor:`, `test:`, `docs:`, `chore:`) và mô tả rõ lý do thay đổi.
