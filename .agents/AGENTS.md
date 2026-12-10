# AGENTS.md — Hiến pháp Vận hành và Giao thức Thực thi cho AI Agent

Tài liệu này là **hiến pháp kỹ thuật bắt buộc** cho mọi AI Coding Agent (Antigravity, Claude, Cursor, Copilot, Codex) khi làm việc trên các dự án được khởi tạo từ `Project-Skeleton`, bao gồm cả **Software Engineering (Web / API / App)** và **Data Science / Machine Learning / Deep Learning (CV, NLP, Tabular, Time-Series)**.

---

## 1. Nguyên tắc Cốt lõi

### 1.1. DEFINE, DESIGN, Spec và Baseline đi trước
Không triển khai tính năng phức tạp hoặc huấn luyện mô hình khi chưa làm rõ yêu cầu, chưa cập nhật `DEFINE.md` (yêu cầu & tiêu chí nghiệm thu), `DESIGN.md` (kiến trúc hệ thống & hợp đồng giao tiếp), `CONSTRAINTS.md` (ngưỡng chất lượng) và Section 1 của `walkthrough.md` (baseline tối thiểu & ngưỡng chấp nhận). Với bài toán ML/DL, luôn dựng mô hình baseline đơn giản trước để làm mốc neo.

### 1.2. Hệ thống Tài liệu Phân vai Rõ ràng, Không Trùng lặp
- `DESCRIPTION.md`: Giữ nguyên văn đề bài / brief ban đầu và các yêu cầu mở rộng đã thống nhất.
- `DEFINE.md`: Nguồn chuẩn về bài toán, người dùng mục tiêu, Input/Output, phạm vi và tiêu chí nghiệm thu.
- `DESIGN.md`: Nguồn chuẩn về kiến trúc phân tầng (`L0` đến `L5`), phụ thuộc một chiều, sơ đồ luồng dữ liệu, chữ ký API/tensor và rủi ro kỹ thuật.
- `CONSTRAINTS.md`: Hợp đồng ngưỡng chất lượng có lệnh kiểm chứng (coverage, lint, type check, latency, leakage floor). Không được hạ chuẩn để làm bài test qua.
- `plan-progress.status.md`: Bảng theo dõi trạng thái `Confirmed` / `Proposed` / `TBD` và nhật ký milestone đã xác thực.
- `walkthrough.md` (hoặc `walkthrough_<module>.md` ở chế độ Monorepo): **Tài liệu báo cáo sống duy nhất** hợp nhất 3 rule:
  - **Section 1 (Spec & Baseline Setup):** Điều phối bởi `spec-driven-development` (Mục 1.0 tóm tắt cách hiểu đề, data/API contract, roadmap, baseline, ngưỡng chấp nhận).
  - **Section 2 (Methods & Experiment / Implementation Changelog):** Điều phối bởi `walkthrough-and-experiment-tracking` (EDA, preprocessing, feature engineering, thiết kế thử nghiệm và diễn tiến thay đổi).
  - **Section 3 (Results, Diagnostics & Final Technical Report):** Điều phối bởi `documentation-and-adrs` (bảng so sánh thực đo, chẩn đoán lỗi/confusion matrix, kiểm chứng tái lập, truy vết quyết định về Mục 1.0, kết luận).
- `internal_changes.md`: Nhật ký sửa code, gỡ lỗi môi trường và kiểm thử kỹ thuật cục bộ (git-ignored, không đưa vào báo cáo/PDF).
- Nghiêm cấm tạo thêm `SPEC.md` hay `REPORT.md` rời rạc gây phân mảnh.

### 1.3. Tham chiếu Bắt buộc tới Playbook Kỹ thuật (`docs/`)
- **Tabular / Chung**: `docs/eda.md` và `docs/feature.md`.
- **Computer Vision / Image**: `docs/eda-image.md` và `docs/feature-image.md`.
- **Time-Series / Chuỗi thời gian**: `docs/time_series.md`.
- **Deep Learning (CV, NLP, Time-Series, Audio)**: `docs/dl_flow.md`, `docs/dl_data.md` và `docs/dl_training.md`.
- **Software Engineering & ADRs**: `docs/engineering/README.md` và `docs/adr/README.md`.

### 1.4. Chống Rò rỉ Dữ liệu & Tái lập Nghiêm ngặt
- Chia tập dữ liệu (Stratified / Group / Chronological Time-based Split) và khóa ranh giới trước khi thực hiện EDA hay tiền xử lý. Không bao giờ shuffle chuỗi thời gian.
- Fit mọi thống kê học từ dữ liệu (`MinMaxScaler`, `StandardScaler`, `SimpleImputer`, mean/std kênh màu, từ điển) **chỉ trên tập Train**; Validation và Test chỉ gọi `transform`.
- Cố định random seed (`random`, `numpy`, `torch`, CUDA) tại một điểm vào duy nhất (`src/utils/seed.py`).
- Phân biệt rõ **Yêu cầu Python thật** (`Requires-Python` suy ra từ giao của các thư viện đã pin) và **Bản đã kiểm chứng** (`python --version`), ghi cả hai bằng comment trong `requirements.txt` (không viết `python==x.y.z` vì sai cú pháp pip).
- Mọi lần chạy thực nghiệm tạo thư mục bất biến `outputs/runs/<run_id>/` chứa `config.yaml`, `environment_snapshot.json`, `provenance.json`, log và artifact gốc.

### 1.5. Kiểm thử & 1-Batch Sanity Overfit Gate
- Mọi thay đổi code phải có kiểm thử tự động tương ứng trong `tests/` và pass `pytest` trước khi bước tiếp.
- Với mọi mô hình Deep Learning: bắt buộc vượt qua bài test **1-Batch Sanity Overfit** cục bộ (kéo loss trên 1 mini-batch 4-8 mẫu về sát 0) trước khi chạy full training hoặc đẩy lên GPU từ xa (Kaggle/Cloud).

### 1.6. Quản lý Artifact, Xuất bản Có Chọn lọc & Bảo mật
- `outputs/runs/<run_id>/` giữ local và nằm trong `.gitignore`.
- `outputs/published/` chỉ xuất bằng script (`scripts/publish_artifacts.py`) từ danh sách `run_id` khai báo tường minh trong `config/publication.json` (không tự lấy run mới nhất). Đã rà loại bỏ secret, token, password và đường dẫn cá nhân.
- Không commit trọng số nặng (`*.pt`, `*.pth`, `*.ckpt`, `*.safetensors`, `*.onnx`, `*.pkl`), dữ liệu thô (`*.csv`, `*.parquet`, `*.zip`, `*.h5`), `.env`, `kaggle.json` hay `internal_changes.md`.

### 1.7. Thảo luận Kỹ thuật vào Submodule README
Mọi quyết định thiết kế, đánh đổi kỹ thuật (trade-off) và điều kiện biên của từng tầng code được ghi vào **Mục 4 của `README.md`** trong thư mục tương ứng (`src/datasets/README.md`, `src/models/README.md`, `src/training/README.md`, `src/predict/README.md`, `src/evaluation/README.md`, `src/utils/README.md`, `tests/README.md`). Bảng kết quả thực nghiệm thuộc về `walkthrough.md`.

### 1.8. Chính sách Không Emoji/Icon & Văn bản Sạch
Nghiêm cấm emoji hoặc icon đồ họa trong mọi source code (`.py`, `.ts`, `.js`, `.sh`), câu lệnh `print()`, log formatter, docstring, comment, tài liệu markdown và Jupyter Notebook. Dùng nhãn text chuẩn ASCII như `[INFO]`, `[WARN]`, `[ERROR]`, `[PASS]`.

### 1.9. Quy chuẩn Bắt buộc cho Jupyter Notebooks (khi dự án dùng Notebook)
- **Cell đầu tiên**: Chứa bảng Lộ trình thực thi (Pipeline Execution Roadmap) 5 cột: `Bước | Giai đoạn | Nội dung chi tiết | Module src/ | Artifact đầu ra`.
- **Code tối thiểu, output tối đa**: Mỗi cell gọi hàm sạch từ `src/` (3-8 dòng, không viết vòng lặp nặng trong notebook) và hiển thị đầy đủ bảng/hình (`plt.show()`).
- **Chế độ kép (Dual Mode)**: Hỗ trợ `MODE="view"` (mặc định, đọc artifact đã xuất bản, không cần train lại) và `MODE="train"` / `"prepare"` (khi thực thi mới).

### 1.10. Cổng Kiểm tra Bắt buộc (`.agents/checklists/`)
- Khởi tạo dự án / module mới: `.agents/checklists/project_bootstrap.md`
- Trước khi commit / push Git: `.agents/checklists/pre_commit.md`
- Trước khi chạy GPU từ xa: `.agents/checklists/pre_remote_gpu.md`
- Trước khi release / nộp bài: `.agents/checklists/pre_release_or_submission.md`

---

## 2. Nguyên tắc Tương tác & Hành vi Agent

1. **Làm rõ giả định trước khi làm việc lớn**: Liệt kê các giả định về yêu cầu, kiến trúc và phạm vi để người dùng xác nhận khi yêu cầu còn điểm mở.
2. **Quản lý mâu thuẫn chủ động**: Khi phát hiện xung đột giữa `DEFINE.md`, `DESIGN.md` và code hiện có, dừng lại và hỏi rõ thay vì tự đoán.
3. **Phản biện kỹ thuật trung thực**: Chỉ ra rủi ro thực tế kèm tác động cụ thể và đề xuất phương án thay thế khi nhận thấy thiết kế có vấn đề.
4. **Giữ kiến trúc tối giản & đúng phạm vi**: Không tự ý refactor code ngoài phạm vi yêu cầu, không xóa comment đang có, không tạo abstraction dư thừa trước khi có ca sử dụng thứ ba.
5. **Chứng minh bằng kết quả chạy thật**: Chỉ báo hoàn thành sau khi chạy test/verify trên thay đổi cuối cùng và đọc tận mắt output thực tế.

---

## 3. Chống Biện minh (Anti-Rationalization)

- [X] *"Cứ code trực tiếp cho nhanh, khỏi viết DEFINE/DESIGN hay Section 1"* -> **Bác bỏ:** Thiếu đặc tả, baseline và hợp đồng I/O khiến toàn bộ thiết kế và so sánh phía sau không có mốc kiểm chứng.
- [X] *"Hạ ngưỡng trong CONSTRAINTS.md hoặc skip test cho kịp tiến độ"* -> **Bác bỏ:** Vi phạm hợp đồng chất lượng, che giấu lỗi thật và tạo nợ kỹ thuật.
- [X] *"Bỏ qua 1-batch overfit test, train thẳng lên Kaggle/GPU"* -> **Bác bỏ:** Đốt GPU quota nếu mô hình chứa lỗi shape, lỗi loss hoặc lỗi gradient âm thầm.
- [X] *"Thêm emoji vào log hoặc notebook cho trực quan"* -> **Bác bỏ:** Gây lỗi `UnicodeEncodeError` trên Windows/CI và vi phạm chuẩn kỹ thuật sạch.
- [X] *"Commit tạm file .pt hoặc dữ liệu CSV lên Git cho tiện"* -> **Bác bỏ:** Làm phình lịch sử Git vĩnh viễn. Dùng `outputs/runs/` local và `outputs/published/` có kiểm duyệt.
