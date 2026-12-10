# Báo cáo Kỹ thuật Sống — <PROJECT_NAME>

Tài liệu sống duy nhất theo dõi bài toán, phương pháp, diễn tiến thay đổi và kết quả thực đo. Không tạo file `SPEC.md` hoặc `REPORT.md` riêng lẻ. Nhật ký gỡ lỗi phần mềm và raw console log giữ tại `internal_changes.md` và `outputs/runs/`, không đưa vào báo cáo.

---

## 1. Bài toán và Thiết kế Tổng thể (Rule 1: `spec-driven-development`)

### 1.0. Đề bài và Phạm vi đã Thống nhất
- Tóm tắt yêu cầu gốc từ [DESCRIPTION.md](DESCRIPTION.md) và [DEFINE.md](DEFINE.md).
- Nêu rõ mục tiêu chính, phạm vi trong/ngoài, ràng buộc hạ tầng và các giả định đã được người dùng xác nhận.

### 1.1. Dữ liệu và Hợp đồng Input / Output (Data / Tensor / API Contract)
- Nguồn dữ liệu hoặc điểm tích hợp hệ thống, schema, kiểu dữ liệu (`dtype`), hình dạng tensor (`shape`) hoặc OpenAPI/Pydantic schema.
- Chiến lược chia tập (`Stratified` / `Group` / `Chronological Time-based Split`), random seed cố định và bất biến chống rò rỉ dữ liệu.

### 1.2. Pipeline Execution Roadmap
| Bước | Giai đoạn | Nội dung chi tiết | Module triển khai (`src/...`) | Artifact đầu ra |
|---|---|---|---|---|
| 1 | Ingestion & Validation | Nạp dữ liệu, kiểm tra schema/integrity, khóa split | `src/datasets/...` | `data/raw/...` |
| 2 | Preprocessing & Features | Làm sạch có chính sách, fit-on-train scaler/encoder | `src/datasets/...` | `outputs/runs/<run_id>/preprocessing/` |
| 3 | Modeling / Core Service | Baseline tối thiểu + mô hình/dịch vụ lõi | `src/models/...`, `src/training/...` | `outputs/runs/<run_id>/models/` |
| 4 | Evaluation & Diagnostics | Tính metric trên đơn vị gốc / test suite, vẽ biểu đồ | `src/evaluation/...` | `outputs/published/` |
| 5 | Serving & Reporting | Inference API / Streamlit UI / HTML Report | `src/predict/...`, `app.py` | `report/index.html` |

### 1.3. Thiết kế So sánh, Baseline & Tiêu chí Nghiệm thu
- Mô hình hoặc phiên bản baseline tối thiểu để làm mốc neo.
- Các biến thể cần đối chiếu và biến được kiểm soát cố định.
- Metric chính và ngưỡng chấp nhận định lượng (chỉ chọn cấu hình trên validation/dev, khóa test cho đánh giá cuối).

---

## 2. Phương pháp và Nhật ký Thực nghiệm (Rule 2: `walkthrough-and-experiment-tracking`)

### 2.1. EDA & Kiểm toán Chất lượng (hoặc Khảo sát Kiến trúc)
- Tính toàn vẹn dữ liệu (NaN, duplicate, corrupt/bounds), phân bố nhãn hoặc kiểm định tính dừng (ADF/KPSS, ACF/PACF).
- Diễn giải ý nghĩa thực tế của từng biểu đồ EDA phục vụ quyết định tiền xử lý.

### 2.2. Tiền xử lý & Kỹ nghệ Đặc trưng
- Thứ tự biến đổi nhân quả, xác nhận scaler/statistics chỉ fit trên tập Train.
- Định nghĩa/công thức đặc trưng, kiểm toán đa cộng tuyến và danh sách đặc trưng thực sự đi vào mô hình.

### 2.3. Kiến trúc Mô hình / Hệ thống & Chiến lược Huấn luyện
- Kiến trúc từng ứng viên, số tham số, kích thước tensor qua từng tầng.
- Hàm loss, optimizer, scheduler, epochs, batch size, sanity overfit test, tuning search space/ngân sách, chiến lược CV.

### 2.4. Diễn tiến Thay đổi & Thực nghiệm (Changelog)
Ghi sau mỗi run hoặc milestone bước ngoặt theo 3 câu hỏi bắt buộc:
- **Run `<run_id>`**:
  1. *Thành phần nào đã thay đổi so với mốc trước?*
  2. *Lý do kỹ thuật thúc đẩy thay đổi?*
  3. *Tác động định lượng thực tế (delta metric, thời gian, bộ nhớ)?*

### 2.5. Môi trường và Tái lập
- Thiết bị thực thi thực tế (Local CPU/GPU hoặc Kaggle GPU) đọc từ `outputs/runs/<run_id>/environment_snapshot.json`.
- Phiên bản Python thực tế, `Requires-Python` và khác biệt môi trường (nếu có).

---

## 3. Kết quả, Chẩn đoán và Kết luận (Rule 3: `documentation-and-adrs`)

### 3.1. Ma trận Kết quả Tổng hợp
*(Toàn bộ bảng kết quả chính đặt tại đây để tránh lặp lại ở Section 2. Điều chỉnh cột theo bài toán thực tế.)*
- **Bảng tổng hợp chính**: Baseline vs các mô hình/phiên bản lõi (kèm tham số, thời gian/độ trễ và chênh lệch tuyệt đối).
- **Nhánh Classification**: Precision, Recall (TPR), F1-Score, FPR và Support theo từng lớp.
- **Nhánh Regression / Time-Series**: RMSE, MAE, MAPE (%), $R^2$ Score, Directional Accuracy (%) và phân rã từng horizon step $h = 1 \dots H$.
- **Nhánh SWE / Web / API**: Tỷ lệ pass unit/integration/E2E, latency p95/p99, security & accessibility audit.

### 3.2. Hội tụ, Tài nguyên & Hành vi Runtime
- Phân tích đường cong Train/Val Loss & Metric, epoch tốt nhất, dấu hiệu overfitting và chi phí RAM/VRAM/Latency.

### 3.3. Chẩn đoán Lỗi & Đọc Biểu đồ Thực tế
- Mở và diễn giải trực tiếp nội dung từng hình trong `outputs/published/` (Confusion Matrix, Prediction Grid, ROC/PR, Actual vs Predicted, Residual Distribution).
- Chỉ rõ cặp lớp nhầm lẫn, lát cắt dữ liệu sai nhiều hoặc pha dịch chuyển phân phối (regime shift).

### 3.4. Kiểm chứng Save/Load, Tái lập & Deliverable UI/API
- Kết quả chạy lệnh tái lập duy nhất (`scripts/reproduce_results.py`), sai số trước/sau nạp checkpoint, xác thực API/UI.

### 3.5. Truy vết Quyết định (Decision Traceability) & ADRs
| Điểm thảo luận (Mục 1.0 / DEFINE) | Quyết định đã chốt | Bằng chứng / ADR liên kết |
|---|---|---|
| ... | ... | ... |

### 3.6. Kết luận, Giới hạn & Nguồn Provenance
- Trả lời thẳng các câu hỏi bài toán ở Mục 1.0.
- Nêu trung thực giới hạn (một seed, ngân sách search, phạm vi dữ liệu, nội dung chưa kiểm chứng).
- Liệt kê tài liệu chính thức, nguồn dữ liệu và truy vết `outputs/published/` -> `provenance.json`.
