# Checklist — Khởi tạo Dự án hoặc Module Mới (Project Bootstrap)

Cổng kiểm tra bắt buộc khi khởi tạo một dự án mới (Profile A: Single-Project) hoặc thêm một subproject/lab mới vào Monorepo (Profile B).

---

## 1. Khung Thư mục (Directory Scaffold)
- [ ] Đã chạy `scripts/init_project.py` (hoặc tạo thủ công) đúng Profile (`single` hoặc `monorepo`) và Domain (`general`, `swe`, `ds-cv`, `ds-nlp`, `ds-tabular`, `time-series`).
- [ ] Đủ các thư mục cốt lõi: `.agents/`, `config/`, `docs/`, `src/`, `scripts/`, `tests/`, `data/`, `outputs/`.
- [ ] Có `.gitkeep` trong các thư mục dữ liệu/artifact trống (`data/raw/`, `data/processed/`, `outputs/runs/`, `outputs/published/`, `models/`, `notebooks/`).
- [ ] Tách bạch `outputs/runs/<run_id>/` (bản gốc local, git-ignored) và `outputs/published/` (evidence công bố).

## 2. Tài liệu Đặc tả & Ràng buộc (Spec First)
- [ ] Đã tạo `DESCRIPTION.md` và dán nguyên văn đề bài / brief gốc vào Mục 1.
- [ ] Đã tạo `DEFINE.md`, `DESIGN.md`, `CONSTRAINTS.md`, `plan-progress.status.md`, `walkthrough.md` và `README.md` từ `.agents/templates/`.
- [ ] Đã tóm tắt cách hiểu đề và chốt các điểm mơ hồ với người dùng trước khi viết code; ghi vào Mục 1.0 của `walkthrough.md` và `DEFINE.md`.
- [ ] Đã xác định baseline tối thiểu (hoặc phiên bản v0 tối giản với SWE) và tiêu chí nghiệm thu định lượng.
- [ ] Không tạo `SPEC.md` hay `REPORT.md` riêng lẻ ngoài khung quy chuẩn.

## 3. Cấu hình & Môi trường (Config & Reproducibility)
- [ ] Đã cấu hình `config/default_config.yaml`, `config/workflow.json`, `config/publication.json` phù hợp bài toán.
- [ ] `requirements.txt` ghi rõ `# Requires-Python` suy ra từ dependencies và bản trình thông dịch đã kiểm chứng (không dùng dòng `python==x.y.z`).
- [ ] `.gitignore` bao phủ đầy đủ `data/`, `outputs/runs/`, checkpoint nặng, `.env`, `internal_changes.md`, đồng thời whitelist có chủ đích `outputs/published/`.

## 4. Khung Mã nguồn & Kiểm thử (Clean Architecture & TDD)
- [ ] `src/utils/` (L0) hoạt động: `config.py`, `seed.py`, `io.py`, `errors.py`, `provenance.py`, `logging_utils.py`.
- [ ] Có `README.md` mô tả hợp đồng I/O và ranh giới cho các phân hệ thực tế trong `src/` và `tests/`.
- [ ] Chạy `pytest tests/ -q` pass 100% trên khung ban đầu trước khi code tính năng mới.

## 5. Xác nhận Cuối
- [ ] Không có emoji/icon trong bất kỳ file khởi tạo nào.
- [ ] Nếu là Monorepo, đã cập nhật danh sách dự án/lab vào `README.md` gốc.
- [ ] Sẵn sàng commit khung khởi tạo sạch lên Git.
