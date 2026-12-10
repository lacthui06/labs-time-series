# 1. PROJECT NAME

- **Official Project Name / Short Name:** <PROJECT_NAME>
- **Tên mô tả:** <Tên đầy đủ Tiếng Việt của dự án / nghiên cứu>
- **Domain:** <Web App / Backend API / CV / NLP / Tabular ML / Financial Time-Series...>
- **Project Type:** <Software Engineering / Supervised Classification / Regression / Multi-step Forecasting...>
- **Mô tả ngắn:** <Tóm tắt mục tiêu, dữ liệu/công nghệ, phương pháp lõi và sản phẩm đầu ra>

**Vai trò tài liệu:** `DEFINE.md` là nguồn chuẩn về yêu cầu, phạm vi, Input/Output và tiêu chí nghiệm thu; `DESCRIPTION.md` lưu đề gốc; `DESIGN.md` mô tả kiến trúc kỹ thuật; `CONSTRAINTS.md` khóa ngưỡng chất lượng; `walkthrough.md` là tài liệu sống duy nhất ghi phương pháp, diễn tiến và kết quả thực đo.

---

# 2. PROBLEM

## 2.1. Current Situation (Hiện trạng)
<Mô tả bối cảnh bài toán thực tế và thách thức kỹ thuật chính>

## 2.2. Pain Points (Điểm đau)
| Nhóm | Vấn đề |
|---|---|
| Người dùng cuối | ... |
| Kỹ sư / Nhà nghiên cứu | ... |
| Ràng buộc bài toán / Dữ liệu | ... |

## 2.3. Impact (Tác động)
<Giá trị thực tiễn hoặc nghiên cứu mà sản phẩm mang lại sau khi hoàn thành>

---

# 3. TARGET USER

| Attribute | Description | Requirement |
|---|---|---|
| User Group | <Đối tượng sử dụng chính> | <Nhu cầu cần đáp ứng> |
| Goals | <Mục tiêu khi dùng hệ thống> | <Chỉ tiêu hoặc kết quả mong đợi> |
| Interface | <Web UI / FastAPI / CLI / Notebooks / HTML Report> | <Yêu cầu ngôn ngữ, 0 emoji, đọc dữ liệu/checkpoint thật> |

---

# 4. INPUT / OUTPUT

## 4.1. Input Specification
- **Nguồn dữ liệu / Đầu vào hệ thống:** <Nguồn dữ liệu công khai, API, database hoặc request schema>
- **Tiền xử lý / Đặc trưng / Validation:** <Các trường bắt buộc, biến đổi nhân quả, quy tắc làm sạch>
- **Cấu hình mặc định (`config/default_config.yaml`):**

| Tham số | Kiểu / Đơn vị | Giá trị Confirmed |
|---|---|---|
| `<param_1>` | `<type>` | `<value>` |

- **Ràng buộc An toàn & Chống Rò rỉ:** <Quy tắc chia tập / Fit-on-train / Schema validation tại biên>

## 4.2. Processing & Validation Architecture
<Mô tả luồng xử lý, chiến lược chia tập hoặc cross-validation, hoặc các luồng nghiệp vụ chính>

## 4.3. Output & UI Specification
- **Outputs / Artifacts:** `outputs/runs/<run_id>/` (local) và `outputs/published/` (evidence xuất bản).
- **Entrypoints & UI / Report:** `scripts/...`, `app.py` (nếu có), `notebooks/` (nếu có), `report/index.html`.

---

# 5. CORE FEATURES & MODELS (Scope Boundary)

1. **<Feature / Model Baseline>:** <Vai trò mốc neo đối chứng>
2. **<Feature / Model Lõi 1>:** <Mô tả chính xác kiến trúc/chức năng>
3. **<Feature / Model Lõi 2>:** <Mô tả chính xác kiến trúc/chức năng>

*(Ghi rõ các thành phần nằm NGOÀI phạm vi để tránh phình scope.)*

---

# 6. EVALUATION CRITERIA

- **Chỉ số đo lường chính:** <Accuracy/Macro F1/TPR/FPR hoặc RMSE/MAE/MAPE/R2/DA hoặc Latency p95/Coverage>
- **Nguyên tắc liêm chính số liệu:** 100% số liệu trích xuất từ log/artifact thật, không bịa đặt hay tự sửa ngưỡng sau khi chạy.
- **Kiểm thử tự động:** Toàn bộ bộ test `pytest tests/ -q` (và floor guard trong `CONSTRAINTS.md`) phải pass trước khi đóng gói bàn giao.
