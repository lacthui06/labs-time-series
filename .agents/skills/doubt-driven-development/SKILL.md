---
name: doubt-driven-development
description: Kích hoạt kiểm toán đối kháng với góc nhìn hoài nghi trước khi chốt các quyết định rủi ro cao trong phần mềm hoặc khi mô hình AI/ML đạt hiệu năng cao bất thường nghi ngờ rò rỉ dữ liệu.
---

# doubt-driven-development

## 1. Tổng quan

Chế độ thất bại nguy hiểm nhất trong kỹ thuật phần mềm và AI là sự tự tin sai lệch (False Confidence): một câu lệnh xóa dữ liệu có vẻ vô hại lại chạy sai phân vùng, một bản vá bảo mật bỏ sót đường lách xác thực, hay một mô hình AI đạt độ chính xác gần tuyệt đối ngay lần thử đầu tiên vì vô tình học lén đáp án từ tập Test.

Skill này buộc agent rời khỏi tâm lý bảo vệ sản phẩm của mình để đóng vai kiểm toán viên đối kháng độc lập: chủ động tìm cách bác bỏ giả thuyết "code/kết quả đã đúng" bằng bằng chứng cụ thể trước khi thông qua.

Nguyên lý then chốt: kết quả tốt bất thường hoặc thao tác rủi ro cao đòi hỏi bằng chứng phản biện mạnh hơn mức bình thường; chỉ được chấp nhận sau khi toàn bộ các phép kiểm toán đều sạch.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Metric mô hình tăng cao bất thường so với baseline, độ khó dataset hoặc ngưỡng kỳ vọng của bài toán (không áp đặt chung một ngưỡng cứng cho cả Accuracy, F1 và ROC-AUC).
  - Thực hiện quyết định rủi ro cao trong phần mềm: xác thực/phân quyền (auth), thao tác xóa/ghi đè không thể hoàn tác, migration dữ liệu production hoặc sửa code lạ chưa hiểu rõ.
  - Chuẩn bị chốt kết quả nộp bài hoặc phát hành chính thức.
- **Điều kiện tiên quyết:**
  - Có phương án thiết kế, diff thay đổi hoặc kết quả thực nghiệm kèm pipeline đầy đủ để truy vết.

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Kế hoạch/diff rủi ro cao hoặc bảng metric bất thường | Báo cáo kiểm toán đối kháng nêu rõ các điểm kiểm tra đã chạy và chưa chạy |
| Code chia tập, tiền xử lý, đường dẫn biên hoặc learning curves | Phán quyết chấp nhận hay bác bỏ kèm nguyên nhân gốc cần khắc phục |

## 4. Quy trình chi tiết

### Bước 1: Kiểm toán Nhánh Phần mềm Rủi ro cao (Adversarial SWE Audit)
Với các thay đổi về auth, bảo mật, migration hoặc thao tác dữ liệu: đặt câu hỏi ngược "kẻ tấn công hoặc trường hợp biên cực đoan sẽ phá luồng này như thế nào?". Kiểm tra race condition, quyền sở hữu tài nguyên (IDOR), đường dẫn phát sinh từ untrusted input, khả năng rollback khi sập giữa chừng và tính đồng bộ giữa code cũ và code mới trong cửa sổ rollout.

### Bước 2: Kiểm toán Rò rỉ Nhãn & Biến Tương lai (Target & Lookahead Leakage)
Với DS/AI: kiểm tra xem có cột đặc trưng nào sinh ra sau thời điểm xảy ra biến cố mục tiêu không (ví dụ dùng giá đóng cửa ngày $t+1$ hoặc rolling mean không `shift(1)` để dự đoán $t+1$). Kiểm tra có cột ID/hash nào tương quan 1-1 với nhãn không.

### Bước 3: Kiểm toán Nhiễm bẩn Tập chia & Fit-on-Train
Kiểm tra `fit_transform()` của scaler, imputer, encoder, TF-IDF hoặc tính toán thống kê Mean/Std có vô tình chạy trước khi tách Train/Val/Test không. Quét trùng lặp mẫu (exact duplicate, MD5 byte hash cho ảnh hoặc normalized text cho NLP) xem có mẫu nào xuất hiện đồng thời ở Train và Test không. Với chuỗi thời gian, xác minh không có target window nào vượt qua biên chia tập.

### Bước 4: Kiểm toán Bẫy Mất cân bằng Lớp & Overfitting
Kiểm tra lại khi Accuracy cao giả tạo: đối chiếu Macro F1, Precision/Recall/FPR của lớp thiểu số và PR-AUC. So sánh đường cong Train loss và Validation loss để phát hiện khoảng cách tổng quát hóa bất thường hoặc hiện tượng mô hình học vẹt bộ kiểm thử.

### Bước 5: Test Hoán vị Nhãn Có Điều kiện (Label Permutation Test)
Khi các bước kiểm tra cấu trúc vẫn còn để lại nghi ngờ lớn về rò rỉ ngầm, chạy test hoán vị nhãn trong ngân sách cho phép: xáo trộn ngẫu nhiên nhãn trên tập Train, giữ nguyên tập đánh giá độc lập, huấn luyện lại và so sánh với baseline ngẫu nhiên (không dùng Accuracy tập Train để kết luận). Chỉ tuyên bố đã chạy nếu có artifact thực tế; nếu không chạy phải ghi rõ giới hạn.

### Bước 6: Lập Báo cáo Phán quyết Minh bạch
Tổng hợp các phép kiểm toán đã làm, bằng chứng đo được, những gì chưa kiểm chứng và phán quyết cuối. Nếu phát hiện lỗi, chuyển ngay sang `debugging-and-error-recovery` để xử lý tận gốc.

## 5. Deliverables

- Báo cáo kiểm toán đối kháng (ghi vào Section 3 của `walkthrough.md` hoặc phần đánh giá rủi ro trong `plan-progress.status.md`).
- Kết quả quét trùng lặp, rà split/fit-on-train và khoảng cách tổng quát hóa.
- Danh sách điểm cần sửa nếu bị bác bỏ.

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| `walkthrough-and-experiment-tracking`, `test-driven-development`, `incremental-implementation` | `documentation-and-adrs` (nếu sạch), `debugging-and-error-recovery` (nếu phát hiện lỗi) |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Duyệt cảm tính vì số đẹp:** Thấy metric cao liền chúc mừng mà không rà rò rỉ. Phòng tránh: xem metric bất thường là tín hiệu cảnh báo ở Bước 2-3.
- **Nhầm lẫn ROC-AUC cao với Accuracy cao:** Bỏ qua kiểm tra ngưỡng và phân bố lớp. Phòng tránh: đọc đủ Confusion Matrix và Macro F1 ở Bước 4.
- **Tuyên bố kết quả kiểm toán khi chưa chạy thật:** Ghi chung chung "đã kiểm tra leakage" mà không đối chiếu code. Phòng tránh: ghi rõ bằng chứng và giới hạn ở Bước 6.

## 8. Definition of Done

- [ ] Đã kiểm tra rò rỉ nhãn, lookahead bias và trùng lặp giữa các tập chia (đối với DS/AI).
- [ ] Đã kiểm tra các chế độ thất bại biên, phân quyền và rollback (đối với SWE rủi ro cao).
- [ ] Đã đối chiếu học đường cong hội tụ và metric từng lớp thiểu số.
- [ ] Phán quyết kèm phạm vi đã kiểm tra và chưa kiểm tra được ghi vào `walkthrough.md`.

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"Accuracy 99% ngay lần đầu chứng tỏ mô hình thiết kế quá chuẩn"* -> **Bác bỏ:** Kết quả vượt xa kỳ vọng ngay vòng đầu thường là dấu hiệu của data leakage hoặc trùng lặp tập chia; phải kiểm toán trước khi tin.
- [X] *"Đoạn code auth/migration này giống mẫu chuẩn rồi, khỏi phản biện thêm"* -> **Bác bỏ:** Lỗi bảo mật và mất dữ liệu thường nằm ở điểm giao tiếp riêng của từng hệ thống.
- [X] *"Test hoán vị hay kiểm tra trùng lặp tốn thời gian, chắc sạch rồi"* -> **Bác bỏ:** Nếu chưa kiểm tra thì phải ghi rõ là chưa kiểm tra và giới hạn kết luận, không được khẳng định đã sạch.
