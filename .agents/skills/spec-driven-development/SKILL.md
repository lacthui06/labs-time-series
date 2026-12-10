---
name: spec-driven-development
description: Soạn đặc tả kỹ thuật toàn diện trước khi viết code thông qua DEFINE.md, DESIGN.md và Section 1 của walkthrough.md, khóa hợp đồng dữ liệu/API, mô hình baseline và ngưỡng nghiệm thu.
---

# spec-driven-development

## 1. Tổng quan

Code là hệ quả của đặc tả, không phải ngược lại. Khi đặc tả rõ ràng, việc triển khai trở nên nhất quán, kiểm thử có căn cứ và các bên thống nhất được thế nào là hoàn thành. Khi đặc tả mơ hồ, mọi dòng code viết ra đều dựa trên phỏng đoán và rất dễ sai lệch yêu cầu gốc.

Skill này hợp nhất quy trình đặc tả cho cả dự án SWE (khóa yêu cầu nghiệp vụ, kiến trúc phân hệ, hợp đồng API và kịch bản kiểm thử trong `DEFINE.md` / `DESIGN.md`) lẫn DS/AI (khóa modality, hợp đồng tensor, chiến lược chia tập chống rò rỉ, hàm loss, baseline và ngưỡng metric trong Section 1 của `walkthrough.md`).

Nguyên lý then chốt: mọi quyết định thiết kế nền tảng phải được chốt bằng văn bản và xác nhận với người dùng trước khi dòng code tính năng hay huấn luyện đầu tiên được viết.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Bắt đầu một dự án mới, lab mới hoặc tính năng phức tạp chưa có đặc tả.
  - Sau khi `interview-me` đã làm rõ yêu cầu.
  - Cần đồng bộ lại hợp đồng Input/Output, kiến trúc hoặc baseline khi phạm vi thay đổi.
- **Điều kiện tiên quyết:**
  - Có `DESCRIPTION.md` (yêu cầu gốc) hoặc bản tóm tắt yêu cầu đã thống nhất.

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Đề bài/yêu cầu gốc trong `DESCRIPTION.md` | Mục 1.0 (cách hiểu đề đã xác nhận) và Section 1 trong `walkthrough.md` |
| Bản làm rõ từ `interview-me` | `DEFINE.md` (Bài toán, User, I/O, Core Features, Acceptance Criteria) |
| Playbook tham chiếu trong `docs/` | `DESIGN.md` (Clean Architecture L0-L5, Contracts, APIs, Milestones, Risks) |

## 4. Quy trình chi tiết

### Bước 1: Làm rõ Đề bài Gốc (Bắt buộc trước mọi thiết kế)
Đọc `DESCRIPTION.md`, tóm tắt ngắn gọn mục tiêu, phạm vi, ràng buộc và sản phẩm đầu ra thành gạch đầu dòng. Liệt kê mọi điểm mơ hồ hoặc giả định cần chốt và chờ người dùng xác nhận trước khi hoàn thiện spec. Ghi bản đã xác nhận vào Mục 1.0 của `walkthrough.md`.

### Bước 2: Khóa Đặc tả Yêu cầu trong `DEFINE.md`
Điền đầy đủ 6 phần chuẩn: Tên & Domain dự án; Hiện trạng và Bảng Pain Points; Đối tượng người dùng mục tiêu; Hợp đồng Input/Output chi tiết (nguồn dữ liệu, cấu hình, quy tắc validation và chống rò rỉ); Danh sách tính năng/mô hình trong phạm vi (nêu rõ cái gì không làm); và Bộ tiêu chí nghiệm thu định lượng.

### Bước 3: Tham chiếu Playbook & Thiết kế Kiến trúc trong `DESIGN.md`
Chọn đúng playbook trong `docs/` theo domain (`eda.md`, `feature.md`, `eda-image.md`, `time_series.md`, `dl_flow.md`, `engineering/`). Thiết kế kiến trúc phân tầng một chiều (`L0 utils` <- `L1 datasets/domain` <- `L2 models/training/services` <- `L3 predict/api` <- `L4 evaluation` <- `L5 app/notebooks/report`), hợp đồng hình dạng tensor hoặc Pydantic/OpenAPI schema, giao diện CLI/API/UI và bảng rủi ro.

### Bước 4: Khóa Chiến lược Chia tập, Baseline & Ngưỡng Chấp nhận
Với DS/AI: chọn chiến lược chia tập không rò rỉ phù hợp bản chất dữ liệu (`StratifiedKFold` cho mẫu độc lập, `GroupKFold` cho dữ liệu theo nhóm/thực thể, `Chronological Time-based Split` / `Walk-Forward CV` tuyệt đối không shuffle cho chuỗi thời gian), chốt mô hình baseline tối thiểu (ví dụ Logistic Regression, Linear Regression, ARIMA, SmallMLP), chọn hàm loss, optimizer và metric chính theo bài toán. Với SWE: chốt phiên bản MVP/v0 tối giản và ngưỡng độ trễ/độ tin cậy.

### Bước 5: Đồng bộ Section 1 của `walkthrough.md`
Ghi tóm tắt đặc tả, bảng Pipeline Execution Roadmap 5 cột và thiết kế so sánh vào Section 1 của `walkthrough.md`. Không tạo file `SPEC.md` rời rạc trùng lặp nội dung với `DEFINE.md` và `walkthrough.md`.

## 5. Deliverables

- `DEFINE.md` và `DESIGN.md` đã hoàn thiện, phân biệt rõ phần Đã chốt (Confirmed) và Đề xuất (Proposed).
- Section 1 đầy đủ trong `walkthrough.md` gồm Mục 1.0, Hợp đồng I/O, Roadmap và Thiết kế so sánh.
- Ngưỡng chấp nhận và baseline định lượng làm mốc neo cho toàn bộ dự án.

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| `interview-me`, `idea-refine`, `using-skills` | `constraint-driven-development`, `planning-and-task-breakdown`, `test-driven-development` |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Thiếu baseline đối chứng:** Làm ngay mô hình phức tạp hoặc tính năng lớn khiến không đo được mức cải thiện thực sự. Phòng tránh: chốt baseline ở Bước 4.
- **Chọn sai chiến lược chia tập:** Dùng random split cho chuỗi thời gian hoặc dữ liệu có nhóm gây rò rỉ dữ liệu. Phòng tránh: kiểm tra nhân quả thời gian và nhóm ở Bước 4.
- **Tạo nhiều file spec chồng chéo:** Sinh thêm `SPEC.md`, `PRD.md` gây lệch thông tin. Phòng tránh: chỉ giữ `DEFINE.md`, `DESIGN.md` và `walkthrough.md` Section 1 theo đúng phân vai.

## 8. Definition of Done

- [ ] Đã tóm tắt đề bài và được người dùng xác nhận các điểm mở ở Mục 1.0.
- [ ] `DEFINE.md` và `DESIGN.md` mô tả đầy đủ I/O contract, phân tầng kiến trúc và tiêu chí nghiệm thu.
- [ ] Đã xác định rõ baseline, metric chính và chiến lược chống rò rỉ dữ liệu (nếu có dữ liệu ML/DL).
- [ ] Section 1 của `walkthrough.md` đã cập nhật đồng bộ trước khi viết code.

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"Bài này nhỏ, viết code luôn khỏi cần DEFINE/DESIGN"* -> **Bác bỏ:** Thiếu spec khiến mất baseline đối chứng, dễ sai hợp đồng tensor/API và khó kiểm thử tự động.
- [X] *"Chia ngẫu nhiên 70/15/15 là chuẩn chung cho mọi dữ liệu"* -> **Bác bỏ:** Dữ liệu chuỗi thời gian hoặc dữ liệu có nhóm sẽ rò rỉ thông tin tương lai/thực thể nếu chia ngẫu nhiên.
- [X] *"Để chạy thử trước rồi viết spec theo kết quả sau"* -> **Bác bỏ:** Viết spec ngược theo kết quả là gian lận phương pháp khoa học (post-hoc rationalization).
