# Checklist — Trước khi Nghiệm thu / Phát hành (Release & Submission Gate)

Cổng kiểm tra cuối cùng trước khi bàn giao dự án phần mềm (Web/API/App) hoặc nộp báo cáo thực nghiệm (DS/ML/DL).

---

## 1. Hoàn thiện Tài liệu Sống & Đặc tả
- [ ] `DEFINE.md`, `DESIGN.md`, `CONSTRAINTS.md` và `plan-progress.status.md` phản ánh đúng hiện trạng triển khai cuối cùng.
- [ ] `walkthrough.md` có đủ 3 Section: Bài toán & Thiết kế -> Phương pháp & Diễn tiến -> Kết quả, Chẩn đoán & Kết luận.
- [ ] Mục 1.0 nêu rõ mục tiêu, phạm vi, ràng buộc; Section 3 có bảng **Decision Traceability** truy vết mọi quyết định về Mục 1.0.
- [ ] Section 2 giải thích phương pháp và diễn tiến thay đổi; bảng kết quả đầy đủ đặt ở Section 3, tránh lặp lại toàn bộ bảng.
- [ ] Không còn placeholder (`TBD`, `TODO`, `<điền sau>`) trong các mục công bố kết quả.

## 2. Tính Xác thực Số liệu & Bộ Chỉ số Theo Domain
- [ ] 100% số liệu trong `README.md`, `walkthrough.md`, `report/` khớp tuyệt đối với artifact trong `outputs/published/` hoặc kết quả test thực đo.
- [ ] Ghi rõ đơn vị, split đánh giá, số lượng mẫu và số chữ số thập phân nhất quán.
- [ ] **Nếu là Classification**: Đủ Test Loss, Accuracy, Macro F1, Precision/Recall(TPR)/F1/FPR theo từng lớp, Confusion Matrix (số đếm + chuẩn hóa hàng), ROC/PR (khi phù hợp).
- [ ] **Nếu là Regression / Time-Series**: Đủ RMSE, MAE, MAPE (%), $R^2$ Score, Directional Accuracy (%), phân rã sai số theo từng horizon step $h = 1 \dots H$, kèm biểu đồ đường cong thực tế vs dự đoán và phân phối phần dư.
- [ ] **Nếu là SWE / Web / API**: Đủ tỷ lệ test pass (unit + integration + E2E), độ trễ p95/p99 hoặc kích thước bundle, kiểm tra browser console sạch (0 error), accessibility và security audit không có lỗi Critical/High chưa xử lý.

## 3. Đọc Hình & Kiểm toán Bằng chứng Trực quan
- [ ] Tất cả hình ảnh và bảng nhúng trong `walkthrough.md` / `report/` đều tồn tại trong `outputs/published/` và xem được ngay sau khi clone.
- [ ] Mọi biểu đồ đã được mở xem và diễn giải nội dung thực tế (cặp lớp nhầm lẫn, lát cắt lỗi, epoch dừng sớm, pha biến động), không chỉ liệt kê đường dẫn file.
- [ ] Nếu có giao diện Web / Streamlit / HTML report: đã kiểm tra hiển thị trên trình duyệt, không tràn khung, không cắt chữ, không dùng raw LaTeX chưa render.

## 4. Kiểm toán Chất lượng, An toàn & Chống Rò rỉ
- [ ] Với DS/AI: đã xác nhận không rò rỉ dữ liệu (`split` khóa trước EDA, `scaler/imputer` fit-on-train only, không rò rỉ nhãn tương lai); ghi rõ phạm vi đã kiểm tra và những phép kiểm chưa chạy.
- [ ] Với SWE/API: đã xác nhận floor trong `CONSTRAINTS.md` sạch, input validation tại boundary đầy đủ, không lộ secret/stack trace, có cơ chế rollback/healthcheck.
- [ ] Checkpoint tốt nhất (nếu có) đã được xác thực save/load với sai số trong tolerance kiểm chứng.
- [ ] Không có emoji/icon hoặc nhật ký sửa code thô (`internal_changes.md`) lẫn vào báo cáo chính thức.

## 5. Tái lập & Trạng thái Bàn giao
- [ ] Có hướng dẫn chạy kiểm chứng / tái lập kết quả bằng một lệnh rõ ràng (ví dụ `pytest tests/ -q` và `python scripts/reproduce_results.py`).
- [ ] Đã ghi rõ `Requires-Python`, bản trình thông dịch kiểm chứng, phiên bản thư viện chính và `environment_snapshot.json`.
- [ ] Các giới hạn (seed duy nhất, ngân sách tuning, phần cứng chưa test) được trình bày trung thực.
- [ ] Working tree sạch, đã push đầy đủ lên remote (hoặc sẵn sàng commit cuối).
