# <PROJECT_NAME> — Software & Pipeline Design Specification

Tài liệu thiết kế kiến trúc kỹ thuật cho `<PROJECT_NAME>`. Nguồn yêu cầu chuẩn: [DEFINE.md](DEFINE.md).

---

## 1. System Architecture

### 1.1. Phong cách Kiến trúc (Layered Clean Architecture)
Phân tách rõ các tầng trách nhiệm, tránh trộn lẫn I/O, tiền xử lý, mô hình và trình bày:
- `L0 Foundation` (`src/utils/`, `config/`): Đọc/kiểm định cấu hình, seed cố định, atomic I/O, checksum, cây Exception, provenance & `environment_snapshot.json`, structured logging.
- `L1 Data / Domain` (`src/datasets/`): Nạp dữ liệu/snapshot, schema validation, chia tập cố định ranh giới (chống leakage), EDA trên Train, cleaning theo policy, trích xuất đặc trưng nhân quả, train-only scaling, Dataset/DataLoader.
- `L2 Core Logic / Modeling & Training` (`src/models/`, `src/training/`): Cài đặt baseline và kiến trúc lõi (hoặc domain services), vòng lặp huấn luyện, sanity overfit, early stopping, Optuna tuning, lưu/nạp checkpoint nguyên tử.
- `L3 Serving / Inference` (`src/predict/`): Điều phối suy luận, rollout/backtest, alignment cohort hoặc REST/FastAPI endpoints (`/health`, `/metadata`, `/predict`).
- `L4 Evaluation & Telemetry` (`src/evaluation/`): Tính toán metrics chuẩn theo domain và engine sinh biểu đồ độc lập.
- `L5 Presentation & Entrypoints`: `scripts/` CLI, `app.py` (Streamlit/Web UI nếu có), `notebooks/` (Dual-Mode nếu có), `report/index.html`.

### 1.2. Quy tắc Phụ thuộc Một chiều
`utils (L0) <- datasets (L1) <- models & training (L2) <- predict (L3)`; tầng `evaluation (L4)` độc lập chỉ đọc mảng/CSV kết quả; tầng `L5` (`app.py`, `scripts/`, `notebooks/`) gọi qua API public của `src/` và artifacts trong `outputs/published/`. Tuyệt đối không import ngược hoặc import vòng.

---

## 2. Cấu trúc Thư mục Dự án

```text
<PROJECT_NAME>/
|-- config/                     # default_config.yaml, workflow.json, publication.json
|-- data/                       # raw/, processed/ (git-ignored nội dung)
|-- docs/                       # Playbooks (eda, feature, time_series, dl_*) + adr/ + engineering/
|-- models/                     # Checkpoint bàn giao nhẹ (nếu whitelist) + manifest/README
|-- notebooks/                  # Notebooks có Roadmap Cell & Dual Mode (view/train)
|-- outputs/
|   |-- runs/<run_id>/          # Bất biến, giữ local (git-ignored)
|   +-- published/              # Bằng chứng xuất bản có chọn lọc (whitelist)
|-- report/                     # Báo cáo HTML, DESIGN_TOKENS.md & Slides
|-- scripts/                    # train.py, eval.py, infer.py, reproduce_results.py, publish_artifacts.py
|-- src/                        # Mã nguồn Clean Architecture (L0-L4)
+-- tests/                      # Kiểm thử tự động PyTest (contract, anti-leakage, sanity, inference)
```

---

## 3. Modules & Responsibilities

| Tầng | Phân hệ | Trách nhiệm chính |
|---|---|---|
| L0 | `src/utils/` | `config.py`, `seed.py`, `io.py`, `errors.py`, `provenance.py`, `logging_utils.py` |
| L1 | `src/datasets/` | Thu thập, validation, splitting, EDA, cleaning, features, scaling, dataset/windows |
| L2 | `src/models/`, `src/training/` | Kiến trúc baseline & lõi, runtime, checkpointing, trainer, tuning |
| L3 | `src/predict/` | Inference, alignment, rollout hoặc API handlers |
| L4 | `src/evaluation/` | Metrics & plotting trả về `fig` |

---

## 4. Data Flow & Contracts

- Mô tả luồng dữ liệu qua từng cổng kiểm định: `Raw Input -> Validation -> Fixed Split -> EDA (Train only) -> Preprocessing (Fit Train) -> Model/Service -> Evaluation -> Published Evidence`.
- Ghi rõ hợp đồng kích thước tensor (ví dụ `X: (B, L, F)`, `Y: (B, H)`) hoặc Pydantic Request/Response schema.

---

## 5. Interface / APIs

- Liệt kê các chữ ký hàm public quan trọng giữa các tầng trong `src/`, tham số CLI trong `scripts/`, các Tab của `app.py` hoặc REST endpoints (`/health`, `/metadata`, `/predict`).

---

## 6. Milestones

- `M0`: Môi trường, cấu hình và bộ khung kiểm thử nền tảng.
- `M1`: `L0 Foundation` (`utils` + `tests/test_config.py`, `test_utils.py`).
- `M2`: `L1 Data Pipeline` (collection, validation, splitting, anti-leakage tests).
- `M3`: `L1 EDA, Preprocessing & Features` (fit-on-train, sanity checks).
- `M4`: `L2 Baseline & Core Models` (sanity overfit gate, checkpointing).
- `M5`: `L3/L4 Evaluation, Tuning & Reproduction` (Holdout test, `reproduce_results.py`).
- `M6`: `L5 UI/API, Publication & Pre-Release Gate` (`publish_artifacts.py`, `report/`, checklist).

---

## 7. Technical Risks & Mitigations

| Rủi ro | Tác động | Phương án phòng ngừa & giảm thiểu |
|---|---|---|
| Rò rỉ dữ liệu / Lookahead bias | Metric ảo, thất bại thực tế | Khóa split trước EDA, fit-on-train only, `assert_no_leak` trong `tests/` |
| Lỗi nguồn dữ liệu / API ngoài bị chặn | Dừng pipeline | Cache snapshot cục bộ bất biến kèm SHA256 |
| CUDA OOM / Overfitting / Train-Serve Skew | Lãng phí compute hoặc sai khi serving | 1-batch sanity test, Early Stopping, dùng chung pipeline `src/datasets/` |
| Hạ chuẩn âm thầm / Lộ secret | Hỏng hợp đồng chất lượng hoặc mất an toàn | `CONSTRAINTS.md` floor guard + `.agents/checklists/pre_commit.md` |
