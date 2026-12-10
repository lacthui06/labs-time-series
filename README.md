# Time-Series Labs — Monorepo Workspace (4 Labs)

Workspace chuẩn hóa theo kiến trúc **Profile B (Monorepo / Multi-Lab)** cho chuỗi 4 bài thực hành Phân tích và Dự báo Chuỗi Thời Gian (Time-Series Analysis & Forecasting).

---

## 1. Cấu trúc Workspace

```text
lab-timeseries/
|-- .agents/            # Hiến pháp AI Agent, 29 skills, 4 checklists, templates dùng chung
|-- docs/               # Playbooks kỹ thuật dùng chung (đặc biệt docs/time_series.md, dl_*.md)
|-- labs/               # 4 bài lab độc lập (DEFINE, DESIGN, CONSTRAINTS, walkthrough, src, tests, notebooks riêng)
|   |-- lab01/          # Lab 1: ACF/PACF, White Noise, Decomposition, Data Quality, Visualization
|   |-- lab02/          # Lab 2: Kiểm định ADF, Sai phân, ARIMA (a10) & SARIMA (AirPassengers)
|   |-- lab03/          # Lab 3: Dự báo đơn biến bằng ML (XGBoost, Random Forest, TimeSeriesSplit - AEP_hourly)
|   +-- lab04/          # Lab 4: Dự báo đa biến (Electricity Load + Weather: VAR, XGBoost, LSTM, Walk-forward)
|-- tests/              # Kiểm thử toàn vẹn governance & zero-emoji cho toàn repo
|-- AGENTS.md           # Con trỏ nhanh tới hiến pháp vận hành
|-- README.md           # Tài liệu hướng dẫn workspace
+-- requirements.txt    # Danh sách thư viện chuẩn cho toàn bộ 4 lab
```

---

## 2. Quy tắc Độc lập Từng Lab

Mỗi thư mục `labs/lab0X/` là một đơn vị thực hành độc lập với đầy đủ tài liệu đặc tả và mã nguồn riêng:
- `labs/lab0X/DESCRIPTION.md`: Nguyên văn đề bài gốc của Lab X.
- `labs/lab0X/DEFINE.md`: Yêu cầu, dataset, biến mục tiêu, I/O và tiêu chí nghiệm thu của Lab X.
- `labs/lab0X/DESIGN.md`: Kiến trúc phân tầng L0–L4, chữ ký hàm/tensor và rủi ro kỹ thuật của Lab X.
- `labs/lab0X/CONSTRAINTS.md`: Ngưỡng chất lượng và lệnh kiểm chứng riêng của Lab X.
- `labs/lab0X/walkthrough.md`: Tài liệu báo cáo sống 3 Section của Lab X.
- `labs/lab0X/config/default_config.yaml`: Tham số cấu hình mặc định của Lab X.
- `labs/lab0X/src/`, `labs/lab0X/tests/`, `labs/lab0X/notebooks/`: Mã nguồn sạch, test PyTest và notebook Dual-Mode.

---

## 3. Lệnh Kiểm thử Nhanh

```powershell
# Kiểm tra toàn vẹn governance & zero-emoji ở gốc
pytest tests/ -q

# Kiểm tra từng lab độc lập
pytest labs/lab01/tests/ labs/lab02/tests/ labs/lab03/tests/ labs/lab04/tests/ -q
```
