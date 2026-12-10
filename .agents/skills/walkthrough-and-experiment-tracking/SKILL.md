---
name: walkthrough-and-experiment-tracking
description: Ghi vết toàn bộ quá trình triển khai, thay đổi cấu hình và kết quả các lần chạy thực nghiệm vào Section 2 của tài liệu sống walkthrough.md, bắt buộc đủ bộ metric và trực tiếp mở đọc diễn giải từng ảnh đầu ra.
---

# walkthrough-and-experiment-tracking

## 1. Tổng quan

Nếu chạy hàng loạt thí nghiệm mà không ghi lại lý do thay đổi giữa các run và tác động định lượng đi kèm, các vòng lặp sau sẽ lặp lại sai lầm cũ hoặc không thể lý giải vì sao cấu hình tốt nhất lại thắng baseline. Tệ hơn nữa, việc chép nhầm số liệu từ màn hình terminal hay chỉ ghi tên file ảnh vào báo cáo mà không mở hình đọc nội dung thực tế làm tài liệu mất hoàn toàn giá trị kiểm toán.

Skill này quản lý quy trình ghi vết tự động vào **Section 2 của tài liệu sống duy nhất `walkthrough.md`** (Rule 2): chụp cấu hình 5 thành phần, trả lời 3 câu hỏi bắt buộc về thay đổi thiết kế, ghi nhận đủ bộ metric theo loại bài toán và bắt buộc mở đọc từng ảnh đầu ra trước khi tổng hợp bảng cuối sang Section 3.

Nguyên lý then chốt: mọi con số và nhận xét phải truy vết trực tiếp về một `run_id` cụ thể có artifact thực trên đĩa; tuyệt đối không dùng placeholder hay suy diễn kết quả chưa chạy.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Ngay sau khi hoàn tất bất kỳ lần chạy huấn luyện, tuning, backtest hoặc milestone đánh giá nào.
  - Khi thay đổi tiền xử lý, bộ đặc trưng, kiến trúc mô hình, hàm loss, chiến lược CV hoặc siêu tham số.
  - Sau khi thu hồi gói artifact từ Kaggle về máy local hoặc xuất evidence bằng `scripts/publish_artifacts.py`.
- **Điều kiện tiên quyết:**
  - Đã có Section 1 (đặc tả và baseline) trong `walkthrough.md`.
  - Đã có `outputs/runs/<run_id>/` (hoặc evidence trong `outputs/published/`) với đầy đủ log, bảng số liệu và hình ảnh.

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Cấu hình run mới (`config.yaml`, `environment_snapshot.json`) | Section 2 trong `walkthrough.md` được cập nhật đầy đủ phương pháp & Experiment Changelog |
| Bảng metrics thực đo và hình ảnh output của run | Phân tích định tính đọc trực tiếp từ từng biểu đồ đầu ra |
| Cấu hình run trước đó để đối chiếu | Đánh dấu run ứng viên tốt nhất theo validation và chênh lệch delta tuyệt đối |

## 4. Quy trình chi tiết

### Bước 1: Chụp Trạng thái Toàn Dòng chảy 5 Thành phần
Với mỗi run mới đáng ghi nhận, lưu lại đủ 5 thành phần theo cấu hình thực tế: (1) Dữ liệu (tên tập, phiên bản split, số mẫu, chiến lược CV); (2) Tiền xử lý & Đặc trưng (phép biến đổi, chuẩn hóa, danh sách đặc trưng thực sự đưa vào model); (3) Mô hình (kiến trúc, số tham số, siêu tham số); (4) Chiến lược huấn luyện (loss, optimizer, LR, scheduler, batch size, số epoch thực chạy/dừng sớm, seed); (5) Bộ Metric theo đúng bài toán — **Classification**: Test Loss, Accuracy, Macro F1, Precision/Recall(TPR)/F1/FPR theo từng lớp kèm tên lớp rõ ràng; **Regression / Time-Series**: RMSE, MAE, MAPE (%), $R^2$ Score, Directional Accuracy (%) kèm phân rã theo bước $h$ ở đúng đơn vị gốc. Với các trial Optuna tuning chỉ đo trên validation, ghi đúng nhãn split validation, không bịa metric test cho từng trial.

### Bước 2: Trả lời 3 Câu hỏi Thiết kế Thí nghiệm (Experiment Changelog)
Ghi ngắn gọn nhưng sắc nét vào nhật ký diễn tiến cho mỗi thay đổi quan trọng: (1) Giai đoạn nào của pipeline đã thay đổi so với run trước; (2) Lý do kỹ thuật thúc đẩy thay đổi đó là gì (ví dụ giảm đa cộng tuyến, chống OOD shift, hạn chế overfitting) — đảm bảo nhất quán với thảo luận ở Mục 1.0; (3) Tác động định lượng thực tế (mức tăng/giảm tuyệt đối, chẳng hạn +1.25 điểm phần trăm Macro F1 hoặc giảm 240 VND MAE).

### Bước 3: Mở và Diễn giải Trực tiếp Từng Ảnh Output
Tuyệt đối không chỉ chèn đường dẫn hình vào tài liệu. Phải kiểm tra thực tế nội dung từng biểu đồ và viết nhận xét có chứng cứ: với **Learning Curves**, nêu rõ epoch hội tụ, epoch tốt nhất và khoảng cách train/val (dấu hiệu overfit/underfit); với **Confusion Matrix**, chỉ rõ các cặp lớp nhầm lẫn nhiều nhất kèm tỷ lệ hàng/cột và đối chiếu bảng TPR/FPR; với **Prediction Grid / Trajectories**, chỉ ra mẫu sai cụ thể, vùng biến động hoặc hiện tượng lan truyền sai số theo bước $h$; với **ROC/PR**, ghi rõ cách gộp (OvR/Macro) và phân biệt Average Precision với diện tích hình thang.

### Bước 4: Phân vai Rạch ròi Giữa Section 2 và Section 3 (Chống Lặp & Chống Nhiễu)
Section 2 tập trung trình bày phương pháp, thiết kế thí nghiệm, diễn tiến thay đổi và dẫn chiếu tới bảng tổng hợp đầy đủ đặt tại Section 3 (tránh chép lặp nguyên bảng ở cả hai phần). Giữ toàn bộ nhật ký sửa lỗi phần mềm, xung đột thư viện và raw console log tại `internal_changes.md` hoặc trong `outputs/runs/`, tuyệt đối không đưa vào `walkthrough.md`.

### Bước 5: Kiểm toán Nhất quán Số liệu Trước khi Chốt
Đối chiếu 100% số liệu trong `walkthrough.md` với file CSV/JSON xuất từ artifact thật; kiểm tra lại môi trường thực thi trong `environment_snapshot.json` (không suy diễn đã chạy GPU/Kaggle nếu run thực tế chạy trên CPU local).

## 5. Deliverables

- Section 2 của `walkthrough.md` cập nhật đầy đủ, mạch lạc, không chứa placeholder.
- Experiment Changelog có đủ 3 câu hỏi cho mỗi run bước ngoặt.
- Nhận xét định tính thực chứng cho toàn bộ hình ảnh trong `outputs/published/`.

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| `environment-and-reproducibility`, `kaggle-remote-execution`, `time-series-dl-pipeline` | `doubt-driven-development`, `documentation-and-adrs`, `version-control-and-artifacts` |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Chỉ liệt kê đường dẫn ảnh mà không phân tích nội dung:** Tài liệu chứa hình nhưng không chỉ ra được cặp lớp nhầm hay pha sai số. Phòng tránh: thực hiện Checklist đọc ảnh ở Bước 3.
- **Chỉ báo cáo Accuracy tổng thể hoặc MSE đã scale:** Che giấu lớp thiểu số bị bỏ quên hoặc làm sai lệch thang đo thực tế. Phòng tránh: ghi đủ bộ metric chuẩn ở Bước 1.
- **Nhầm lẫn "điểm phần trăm" với "phần trăm tương đối":** Nói tăng 2% khi thực ra là tăng 2 điểm phần trăm từ 80% lên 82%. Phòng tránh: luôn ghi rõ "điểm phần trăm" (percentage points) hoặc delta tuyệt đối kèm đơn vị.

## 8. Definition of Done

- [ ] Mọi run công bố đều truy vết được rõ `run_id`, cấu hình và thiết bị chạy thật.
- [ ] Trả lời đủ 3 câu hỏi thiết kế cho các thay đổi chính trong Experiment Changelog.
- [ ] Đủ bộ metric chuẩn theo đúng loại bài toán (Classification hoặc Regression/Time-Series), ghi rõ split.
- [ ] Mọi biểu đồ đều có phân tích chứng cứ đọc trực tiếp từ ảnh thật.
- [ ] Không còn placeholder và 100% số liệu khớp artifact trên đĩa.

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"Chạy xong hết tất cả các mô hình rồi ghi lại một thể"* -> **Bác bỏ:** Sau vài ngày thử nghiệm, lý do thay đổi hyperparameter và các phát hiện nhỏ ở run trung gian sẽ bị quên sạch.
- [X] *"Chèn hình vào markdown là người đọc tự xem hiểu rồi"* -> **Bác bỏ:** Báo cáo kỹ thuật đòi hỏi phân tích bằng chứng từ hình ảnh để chứng minh người thực hiện đã kiểm tra và rút ra kết luận đúng.
- [X] *"Điền tạm số ước lượng trước, chạy lại xong sửa sau"* -> **Bác bỏ:** Số liệu ước lượng dễ bị sót lại trong bản cuối và vi phạm tuyệt đối nguyên tắc trung thực số liệu.
