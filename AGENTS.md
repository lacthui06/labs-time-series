# AGENTS.md — Hiến pháp Vận hành AI Coding Agent (Monorepo)

Workspace này áp dụng bộ quy chuẩn kỹ thuật hợp nhất trong `.agents/` cho **4 bài lab Time-Series** đặt trong `labs/lab01/` đến `labs/lab04/`.

## Đọc trước khi hành động
1. Hiến pháp đầy đủ: [.agents/AGENTS.md](.agents/AGENTS.md)
2. Bảng định tuyến 29 Skills: [.agents/skills/INDEX.md](.agents/skills/INDEX.md)
3. Danh sách 4 lab: [labs/README.md](labs/README.md)
4. Tài liệu chuẩn của từng lab (`labs/lab0X/`): `DESCRIPTION.md`, `DEFINE.md`, `DESIGN.md`, `CONSTRAINTS.md`, `walkthrough.md`, `plan-progress.status.md`.

## Tóm tắt Bất biến Bắt buộc
- **Spec, DEFINE/DESIGN và Baseline đi trước**: Không viết code tính năng hoặc mô hình mới khi chưa cập nhật `DEFINE.md`, `DESIGN.md` và Section 1 của `walkthrough.md` trong `labs/lab0X/` tương ứng.
- **Không bịa đặt số liệu**: Mọi metric, kết quả test, benchmark chỉ được ghi sau khi chạy thực tế và trích từ artifact trong `labs/lab0X/outputs/runs/<run_id>/` hoặc log test thật.
- **Chống rò rỉ dữ liệu (DS/AI)**: Khóa split theo thời gian (không shuffle); fit scaler/imputer/encoder chỉ trên Train.
- **Chất lượng phần mềm (SWE/AI)**: Không tự ý bỏ qua test, không chèn `# noqa` / `@ts-ignore` / stub để ép pass check, giữ nguyên `CONSTRAINTS.md`.
- **Văn bản sạch**: Tuyệt đối không dùng emoji hoặc icon đồ họa trong code, log, comment, docstring, markdown và notebook.
