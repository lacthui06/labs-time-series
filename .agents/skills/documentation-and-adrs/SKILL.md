---
name: documentation-and-adrs
description: Hoàn thiện Section 3 của tài liệu sống walkthrough.md (ma trận kết quả, chẩn đoán lỗi, kiểm chứng save/load, truy vết quyết định về Mục 1.0, Model Card) và ghi Architecture Decision Records (ADRs) cùng tài liệu dự án sạch.
---

# documentation-and-adrs

## 1. Tổng quan

Tài liệu kỹ thuật không phải thủ tục hành chính đối phó mà là bằng chứng khoa học và trí nhớ kiến trúc dài hạn của hệ thống. Một dự án hoàn thiện cần trả lời thuyết phục 3 câu hỏi: (1) Hệ thống hoặc mô hình đạt được kết quả cụ thể gì; (2) Vì sao lại đạt kết quả đó và các đánh đổi kiến trúc đã chọn là gì; (3) Còn những hạn chế, điểm mù và bước tiếp theo nào.

Skill này quản lý **Section 3 của `walkthrough.md`** (Rule 3), việc đồng bộ `README.md`, `report/index.html`, Model Card (với dự án ML/DL) và ghi nhận **Architecture Decision Records (`docs/adr/`)** cho các quyết định thiết kế dài hạn.

Nguyên lý then chốt: viết bằng văn phong kỹ thuật trung tính (ngôi thứ ba, không lối kể chuyện hay đại từ nhân xưng), mọi con số phải khớp 100% với artifact thực và mọi quyết định thiết kế đều truy vết ngược được về Mục 1.0.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Hoàn tất các thử nghiệm/tính năng chính và chuẩn bị tổng hợp Section 3 của `walkthrough.md` hoặc xuất báo cáo HTML/PDF.
  - Cần ghi lại lý do đằng sau một quyết định kiến trúc quan trọng (chọn mô hình, DB, API, hàm loss, chiến lược CV) vào `docs/adr/`.
  - Cần hoàn thiện Model Card, kiểm chứng save/load checkpoint, cập nhật `README.md` và vượt qua checklist `pre_release_or_submission.md`.
- **Điều kiện tiên quyết:**
  - Section 1 (`spec-driven-development`) và Section 2 (`walkthrough-and-experiment-tracking`) đã đầy đủ.
  - Đã có artifact thực đo trong `outputs/published/` và kết quả kiểm toán từ `doubt-driven-development`.

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Section 1 & Section 2 đã hoàn tất cùng artifact `outputs/published/` | Section 3 hoàn chỉnh trong `walkthrough.md` (Ma trận cuối, Chẩn đoán, Traceability, Kết luận) |
| Phán quyết từ `doubt-driven-development` và kiểm thử `pytest` | File ADR trong `docs/adr/` cho quyết định kiến trúc trọng yếu |
| | `README.md` đồng bộ số liệu thật và `report/index.html` (nếu dựng báo cáo HTML) |

## 4. Quy trình chi tiết

### Bước 1: Xây dựng Ma trận Đánh giá Định lượng Cuối cùng
Tổng hợp bảng so sánh chuẩn xác nhất tại Section 3.1 (Baseline đối chứng vs các mô hình/phiên bản lõi), ghi rõ đơn vị, tập đánh giá, số lượng mẫu, thời gian/tài nguyên đo được (tham số, latency, RAM/VRAM) và chênh lệch tuyệt đối (delta). Với Classification: ghi đủ Test Loss, Accuracy, Macro F1, Precision/Recall(TPR)/F1/FPR và support theo từng lớp. Với Regression/Time-Series: ghi đủ RMSE, MAE, MAPE (%), $R^2$ Score, Directional Accuracy (%) và phân rã từng step. Nếu một chỉ số không đo trong artifact thì ghi rõ `"not logged"`, không điền số giả.

### Bước 2: Chẩn đoán Lỗi & Đọc Biểu đồ Thực tế
Mở đọc trực tiếp từng ảnh trong `outputs/published/`: với Confusion Matrix, đọc từng ô ngoài đường chéo lớn nhất và giải thích nguyên nhân hình thái/ngữ nghĩa; với Prediction Grid hoặc đường cong dự báo, chỉ ra các ca sai tiêu biểu, lát cắt yếu nhất hoặc hiện tượng suy giảm khi thị trường chuyển pha (regime shift); tránh suy luận nhân quả tuyệt đối khi chỉ quan sát tương quan hoặc chạy một seed duy nhất.

### Bước 3: Kiểm chứng Save/Load Checkpoint & Tái lập 1 Lệnh
Ghi nhận kết quả kiểm tra nạp lại checkpoint tốt nhất và chạy đánh giá trên tập kiểm thử độc lập (sai số khớp trong tolerance dấu phẩy động đã đo), đường dẫn checkpoint/manifest và lệnh tái lập duy nhất (`scripts/reproduce_results.py`).

### Bước 4: Lập Bảng Truy vết Quyết định (Decision Traceability) & Chuẩn hóa Văn phong
Lập bảng nối từng quyết định kỹ thuật quan trọng (kiến trúc, đặc trưng, chia tập, loss, ngưỡng, hạ tầng) về đúng điểm thảo luận ở Mục 1.0 của `walkthrough.md` và `DEFINE.md`. Sử dụng văn phong kỹ thuật khách quan, nhất quán, không chứa emoji/icon, không dính nhật ký gỡ lỗi phần mềm từ `internal_changes.md`.

### Bước 5: Soạn Model Card & Architecture Decision Records (`docs/adr/`)
Với các quyết định kiến trúc dài hạn, tạo file ADR ghi rõ: Bối cảnh, Quyết định, Phương án thay thế đã cân nhắc (kèm lý do loại) và Hệ quả/Đánh đổi. Với mô hình AI/ML, ghi tóm tắt Model Card gồm mục đích sử dụng phù hợp, dữ liệu huấn luyện, phạm vi hạn chế và các rủi ro sai lệch đã biết.

### Bước 6: Đồng bộ `README.md`, Báo cáo HTML/PDF & Kiểm định Cuối
Cập nhật bảng tóm tắt trong `README.md` khớp hoàn toàn với Section 3 của `walkthrough.md`; chạy `scripts/generate_html_report.py` (nếu có) và mở kiểm tra thực tế sản phẩm HTML/PDF (số trang, bảng, caption, font Tiếng Việt, không tràn khung, không raw LaTeX chưa render). Rà soát lại toàn bộ bằng `.agents/checklists/pre_release_or_submission.md`.

## 5. Deliverables

- Section 3 hoàn chỉnh trong `walkthrough.md` (Ma trận cuối, Chẩn đoán, Tái lập, Truy vết, Giới hạn, Provenance).
- Các file ADR trong `docs/adr/` (khi có quyết định kiến trúc mới).
- `README.md` và báo cáo HTML/Slides (nếu dùng) khớp 100% số liệu thật trong `outputs/published/`.

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| `walkthrough-and-experiment-tracking`, `doubt-driven-development`, `api-and-interface-design`, `code-simplification` | `version-control-and-artifacts`, `shipping-and-launch`, Checklist `pre_release_or_submission.md` |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Tạo thêm file `REPORT.md` tách rời khỏi `walkthrough.md`:** Gây phân mảnh và lệch số liệu giữa hai tài liệu. Phòng tránh: giữ `walkthrough.md` làm nguồn báo cáo duy nhất.
- **Lệch số liệu giữa `README.md`, `walkthrough.md` và `report/index.html`:** Sửa một chỗ quên cập nhật chỗ khác. Phòng tránh: trích xuất trực tiếp từ CSV/JSON trong `outputs/published/` và đối chiếu ở Bước 6.
- **Khẳng định số trang hoặc độ đẹp PDF/HTML khi chưa render mở xem:** Dẫn tới lỗi tràn bảng hoặc vỡ công thức. Phòng tránh: mở kiểm tra file xuất thực tế.

## 8. Definition of Done

- [ ] `walkthrough.md` đủ cả 3 Section theo cấu trúc chuẩn, không còn placeholder.
- [ ] Mọi bảng số liệu khớp 100% với `outputs/published/` và ghi rõ nguồn artifact/run ID.
- [ ] Có bảng Decision Traceability truy vết về Mục 1.0 và phân tích lỗi dựa trên ảnh thật.
- [ ] Đã cập nhật ADRs cho các quyết định kiến trúc trọng yếu và đồng bộ `README.md`.
- [ ] Đã vượt qua toàn bộ `.agents/checklists/pre_release_or_submission.md`.

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"Viết thêm file `REPORT.md` riêng cho giống cấu trúc bài nộp"* -> **Bác bỏ:** Hai nguồn báo cáo song song tất yếu dẫn tới lệch số liệu; dùng `walkthrough.md` là nguồn biên tập duy nhất cho mọi bản xuất HTML/PDF.
- [X] *"Kết quả đã chạy xong rồi, tóm tắt nhanh vài dòng kết luận là đủ"* -> **Bác bỏ:** Thiếu phân tích lát cắt lỗi, hạn chế và truy vết quyết định khiến báo cáo mất giá trị khoa học và khó tái lập.
- [X] *"Không cần viết ADR vì người viết code vẫn còn nhớ lý do chọn"* -> **Bác bỏ:** Sau vài tuần hoặc khi bàn giao cho người/agent khác, lý do loại bỏ các phương án thay thế sẽ bị quên và dẫn tới lặp lại tranh luận cũ.
