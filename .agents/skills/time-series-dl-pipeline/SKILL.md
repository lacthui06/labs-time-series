---
name: time-series-dl-pipeline
description: Hướng dẫn quy trình chuẩn end-to-end cho bài toán chuỗi thời gian (EDA tính dừng ADF/KPSS, ACF/PACF, phân chia thời gian chống rò rỉ, train-only scaler, cửa sổ trượt, PyTorch LSTM/1D-CNN và đánh giá đa bước).
---

# time-series-dl-pipeline

## 1. Tổng quan

Dữ liệu chuỗi thời gian (tài chính, cảm biến, lưu lượng) mang hai đặc thù cốt tử: tính nhân quả một chiều theo thời gian và tính không dừng (non-stationarity / regime shift). Nếu áp dụng máy móc cách làm dữ liệu bảng thông thường — như random shuffle, điền thiếu bằng trung bình toàn cục hoặc fit scaler trước khi tách tập — mô hình sẽ bị rò rỉ thông tin tương lai (Lookahead Bias) và cho ra các chỉ số đẹp giả tạo nhưng thất bại thảm hại khi dự báo thực tế.

Skill này chuẩn hóa toàn bộ vòng đời xử lý chuỗi thời gian kết hợp với `docs/time_series.md`, `docs/dl_data.md`, `docs/dl_training.md` và `docs/dl_flow.md`: từ kiểm định tính dừng, khóa ranh giới thời gian, tạo đặc trưng nhân quả có `shift(1)`, kiểm định chéo Walk-Forward (Expanding vs Fixed Rolling, Cold Start vs Warm Start), huấn luyện baseline và học sâu (Linear Regression, ARIMA, LSTM, 1D-CNN), tới đánh giá hồi quy đa bước.

Nguyên lý then chốt: bảo toàn tuyệt đối thứ tự nhân quả thời gian ở mọi phép biến đổi và luôn đưa dữ liệu hoặc mục tiêu không dừng về không gian dừng để mô hình khái quát hóa khi dịch chuyển xu hướng.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Xây dựng bài toán hồi quy hoặc phân loại trên chuỗi thời gian (giá cổ phiếu, nhu cầu tiêu thụ, chuỗi cảm biến IoT).
  - Thực hiện EDA chuỗi thời gian (ADF, KPSS, phân rã mùa vụ, ACF/PACF), kỹ nghệ đặc trưng nhân quả, cắt cửa sổ trượt `make_windows` hoặc huấn luyện đa bước $H \ge 1$.
  - Đánh giá các chỉ số hồi quy chuỗi thời gian (RMSE, MAE, MAPE, $R^2$, Directional Accuracy) và phân tích lan truyền sai số theo từng bước.
- **Điều kiện tiên quyết:**
  - Đã có snapshot dữ liệu thô có trục thời gian rõ ràng và xác định được Lookback $L$, Horizon $H$ trong `DEFINE.md`.

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Chuỗi thời gian thô có `DatetimeIndex` và cột mục tiêu | Bản chia Train/Val/Test cố định biên thời gian không shuffle |
| Tham số Lookback $L$, Horizon $H$ và cấu hình mô hình | Tập đặc trưng nhân quả dừng $I(0)$ và `ScalerState` fit chỉ trên Train |
| | Kết quả đối đầu Baseline vs Deep Learning kèm đồ thị và bảng metric theo từng bước $h = 1 \dots H$ |

## 4. Quy trình chi tiết

### Bước 1: Khóa Ranh giới Thời gian Trước khi Khảo sát (Chronological Split)
Chuyển trục ngày về `datetime64`, sắp xếp tăng dần và tôn trọng lịch giao dịch thực tế (không tự ý nội suy giá ma qua ngày nghỉ lễ hoặc cuối tuần). Khóa cứng ranh giới Train / Validation / Test theo thứ tự thời gian tuyến tính trước khi thực hiện EDA hay tính toán bất kỳ thống kê nào; tuyệt đối cấm `shuffle=True` trên tập gốc. Nếu áp dụng Walk-Forward Cross-Validation, tách rõ hai cơ chế Expanding Window và Fixed Rolling Window trên tập phát triển và giữ niêm phong hoàn toàn tập Holdout Test cho đánh giá cuối.

### Bước 2: EDA Tính dừng, Mùa vụ & Tự tương quan Chỉ trên Train
Thực hiện trên tập Train theo `docs/time_series.md`: kiểm định nghiệm đơn vị ADF (`p < 0.05` là dừng) và KPSS (`p >= 0.05` là dừng) để chứng minh chuỗi giá gốc $I(1)$ cần biến đổi sang Log Return hoặc sai phân bậc 1 dừng $I(0)$. Phân rã mùa vụ (`seasonal_decompose`), hiệu ứng lịch giao dịch và đọc đồ thị ACF/PACF để làm cơ sở khoa học chọn bậc tự hồi quy ARIMA và chiều dài cửa sổ lookback $L$.

### Bước 3: Kỹ nghệ Đặc trưng Nhân quả & Train-Only Scaling
Mọi đặc trưng trượt hoặc độ trễ tại thời điểm $t$ phải dịch chuyển đúng quy tắc nhân quả (`shift(1)` hoặc chỉ dùng dữ liệu đã đóng cửa tới hết phiên $t$) để tuyệt đối không dùng thông tin chưa xảy ra. Kiểm tra tương quan và loại bỏ đặc trưng đa cộng tuyến cao gây nhiễu cho mạng nơ-ron trên cửa sổ ngắn. Khởi tạo và gọi `fit()` của `MinMaxScaler` hoặc `StandardScaler` **chỉ trên tập Train** tương ứng của từng split/fold, không cắt ngưỡng (clip) trên tập Test để cho phép mô hình xử lý khi giá vượt đỉnh lịch sử.

### Bước 4: Đóng gói Cửa sổ Trượt & Chống Tràn Ranh giới (Windowing & Anti-Leakage)
Cắt đầu vào quá khứ $L$ phiên và mục tiêu $H$ phiên tương lai, kèm kiểm tra `assert_no_leak` bảo đảm không có target $t+1 \dots t+H$ nào tràn qua ranh giới kết thúc của phân vùng Train hoặc Validation. Với mạng Deep Learning chịu ảnh hưởng bởi Out-of-Distribution Shift khi mức giá tuyệt đối thay đổi mạnh, ưu tiên dự báo trên không gian Log Return dừng $I(0)$ rồi khôi phục lại đơn vị giá gốc theo công thức nhân quả tại thời điểm origin $t$.

### Bước 5: Huấn luyện Đối đầu Baselines và Deep Learning (Sanity -> Cold/Warm)
Luôn chạy baseline thống kê trên cùng tập cửa sổ (`assert_common_cohort`): Linear Regression và `ARIMA(p,d,q)` (trượt rolling-origin với `refit=False` hoặc chính sách thống nhất). Với LSTM và 1D-CNN, bắt buộc pass bài test 1-batch sanity overfit, sau đó huấn luyện với AdamW, LR Scheduler, Gradient Clipping (`max_norm=1.0`) và Early Stopping trên `val_loss`. So sánh công bằng chiến lược Cold Start (TH1) và Warm Start (TH2) nếu chạy nhiều fold CV.

### Bước 6: Nghịch đảo Chuẩn hóa & Đánh giá Đa bước Toàn diện
Chuyển toàn bộ giá trị dự đoán và thực tế về đúng đơn vị gốc trước khi tính toán metric (không đọc MSE đã scale như sai số đơn vị thật). Tính đủ 5 chỉ số chuẩn: RMSE, MAE, MAPE (%), $R^2$ Score và Directional Accuracy — DA (%) tính so với giá tại origin $t$. Tính riêng bảng phân rã sai số theo từng bước $h = 1 \dots H$ để đối chiếu chiến lược Direct Multi-Output với Recursive Rollout và trực quan hóa đường cong thực tế vs dự đoán, phân phối phần dư, heatmap hiệu năng.

## 5. Deliverables

- Báo cáo EDA chuỗi thời gian (ADF/KPSS, ACF/PACF, mùa vụ) chỉ thực hiện trên Train.
- Pipeline `src/datasets/` chống leakage hoàn chỉnh kèm unit test biên thời gian.
- Bảng đối chiếu công bằng các mô hình Baseline vs DL (Single-step và Multi-step) trên cùng cohort.
- Bộ biểu đồ trực quan chuẩn hóa (Actual vs Predicted, Error by Step, Residual Distribution) lưu tại `outputs/published/`.

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| `spec-driven-development`, `planning-and-task-breakdown` | `walkthrough-and-experiment-tracking`, `doubt-driven-development`, `documentation-and-adrs`, `api-and-interface-design` |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Lookahead Bias do quên `shift(1)` hoặc fit scaler toàn cục:** Làm metric validation đẹp bất thường nhưng thất bại khi live forecast. Phòng tránh: viết test kiểm tra rò rỉ biên và fit-on-train ở Bước 3-4.
- **Dự báo trực tiếp mức giá thô bằng LSTM/CNN khi giá phá đỉnh lịch sử:** Mạng bị bão hòa hàm kích hoạt và dự báo bẹp xuống trần giá tập Train. Phòng tránh: chuyển sang dự báo Log Return dừng $I(0)$ rồi khôi phục giá ở Bước 4.
- **So sánh lệch cohort giữa các mô hình:** ARIMA và LSTM đánh giá trên số cửa sổ test khác nhau do cắt biên khác nhau. Phòng tránh: dùng `assert_common_cohort` trước khi lập bảng ở Bước 5-6.

## 8. Definition of Done

- [ ] Đã khóa chia tập theo trục thời gian trước khi EDA và chứng minh 0 mẫu/target rò rỉ qua biên.
- [ ] Đã kiểm định ADF/KPSS, phân tích tự tương quan và kiểm chứng train-only scaling.
- [ ] Đã chạy đối đầu đủ cả Baseline (Linear/ARIMA) lẫn DL trên cùng tập cohort Test.
- [ ] Đã tính đầy đủ 5 metric ở đơn vị thực tế cho cả gộp chung và từng bước $h = 1 \dots H$, kèm biểu đồ phân tích phần dư.

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"Dùng `train_test_split(shuffle=True)` cho đều phân phối giá ở cả 3 tập"* -> **Bác bỏ:** Xáo trộn chuỗi thời gian cho phép mô hình nhìn thấy phiên ngày mai để đoán hôm nay, phá hủy hoàn toàn giá trị thực tế.
- [X] *"Đưa thêm 20 chỉ báo kỹ thuật vào mạng cho model tự lọc"* -> **Bác bỏ:** Trên chuỗi tài chính ngắn hoặc cửa sổ $L$ nhỏ, các chỉ báo đa cộng tuyến làm mạng nơ-ron overfit nhanh chóng; phải kiểm toán tương quan và giữ tập đặc trưng trực giao.
- [X] *"Đo MSE trên dữ liệu đã MinMaxScaler là đủ so sánh rồi"* -> **Bác bỏ:** Báo cáo kỹ thuật bắt buộc quy đổi về đơn vị thật (VND/USD) và giữ nguyên độ nhạy khi tính MAPE/R2 theo chính sách xử lý giá trị 0/hằng.
