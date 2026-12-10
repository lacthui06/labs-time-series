# Template Trình Bày Slide — Bài Toán & Thiết Kế Tổng Thể (<PROJECT_NAME>)

> **Mục đích:** Khung 10 slide chuẩn cho bảo vệ đề cương, báo cáo giữa kỳ hoặc thuyết trình kiến trúc giải pháp (hỗ trợ cả SWE và DS/AI).
> **Định dạng:** Tương thích Markdown Marp/Slidev hoặc chuyển sang HTML Presentation (`report/`), Google Slides, PowerPoint.
> **Quy chuẩn:** Mỗi slide có một trọng tâm chính, ưu tiên sơ đồ/bảng số liệu hơn đoạn chữ dài, đi kèm đề xuất bố cục (`Visual Layout`) và lời thoại gợi ý (`Presenter Notes`).

---

<!-- slide -->
## Slide 1: Bìa Báo Cáo (Title Slide)
- **Tiêu đề lớn:** <TÊN ĐỀ TÀI / HỆ THỐNG>
- **Tiêu đề phụ:** <Mô tả ngắn phạm vi, dữ liệu hoặc công nghệ lõi>
- **Thông tin:**
  - Người thực hiện / Nhóm: `<AUTHOR>`
  - Hướng dẫn / Reviewer: `<REVIEWER>`
  - Ngày báo cáo: `<YYYY-MM-DD>`

> **Visual Layout:** Nền sáng theo `DESIGN_TOKENS.md`, 1 hình minh họa khái niệm (ghi nhãn minh họa, không lấy làm số liệu thật).
> **Presenter Notes:** *"Kính chào hội đồng / đồng nghiệp, hôm nay xin trình bày tổng quan bài toán và thiết kế kỹ thuật cho dự án <PROJECT_NAME>..."*

---

<!-- slide -->
## Slide 2: Bối Cảnh & Động Lực (Motivation & Pain Points)
- **Thực trạng:** <Bối cảnh thực tế hoặc dữ liệu mục tiêu>
- **Điểm đau (Pain Points):**
  - <Nỗi đau 1 của người dùng cuối>
  - <Nỗi đau 2 của người phát triển / quy trình cũ>
  - <Hạn chế kỹ thuật của giải pháp truyền thống>
- **Mục tiêu cốt lõi:** <Mục tiêu đo lường được của hệ thống>

> **Visual Layout:** 2 cột — Trái: 3 điểm đau cô đọng; Phải: Sơ đồ hoặc biểu đồ minh họa khoảng trống giải pháp.
> **Presenter Notes:** *"Xuất phát từ các điểm nghẽn hiện tại..., dự án hướng tới mục tiêu giải quyết trực tiếp thông qua..."*

---

<!-- slide -->
## Slide 3: Đối Tượng Sử Dụng & Phạm Vi Bài Toán (Users & Scope)
- **Đối tượng sử dụng:**
  - <Nhóm người dùng 1>: <Nhu cầu và giá trị nhận được>
  - <Nhóm người dùng 2>: <Nhu cầu và giá trị nhận được>
- **Phạm vi triển khai:**
  - **Trong phạm vi (In-scope):** <Nguồn dữ liệu / tính năng cốt lõi / mô hình chọn>
  - **Ngoài phạm vi (Out-of-scope):** <Những gì chưa làm ở phiên bản này>

> **Visual Layout:** 2 thẻ song song [Target Users] và [Scope Boundary].
> **Presenter Notes:** *"Để giữ hệ thống tập trung và kiểm chứng được, phạm vi được khóa rõ giữa các tính năng cốt lõi và phần mở rộng sau..."*

---

<!-- slide -->
## Slide 4: Hợp Đồng Dữ Liệu & Định Hình Bài Toán (Problem Formulation & Contract)
- **Loại bài toán:** <Supervised Learning / Time-Series / Web API / Fullstack App>
- **Hợp đồng Đầu vào / Đầu ra:**
  - **Input:** <Schema đầu vào hoặc Tensor shape $(B, L, F)$ / $(B, C, H, W)$>
  - **Output:** <Schema đầu ra hoặc Tensor dự đoán $(B, H)$ / $(B, K)$>
- **Hàm tối ưu / Ràng buộc:** <Hàm loss hoặc cam kết độ trễ/độ chính xác>

> **Visual Layout:** Sơ đồ luồng biến đổi từ Input Contract -> Core Processing -> Output Contract.
> **Presenter Notes:** *"Mọi dữ liệu đi qua biên hệ thống đều tuân thủ hợp đồng đầu vào và đầu ra chặt chẽ..."*

---

<!-- slide -->
## Slide 5: Kỷ Luật Dữ Liệu, Bảo Mật & Chống Rò Rỉ (Integrity & Anti-Leakage)
- **Chiến lược phân chia / kiểm soát biên:**
  - <Với DS/AI: Stratified / Group / Chronological Split + Fit-on-Train Only>
  - <Với SWE: Schema validation tại biên + Auth/Authz + Không lộ secret>
- **Sàn chất lượng (`CONSTRAINTS.md`):** <Test coverage, Floor guard, 0 emoji, 1-batch sanity>

> **Visual Layout:** Thanh ranh giới phân vùng Train / Val / Test (hoặc Trust Boundaries STRIDE).
> **Presenter Notes:** *"Để đảm bảo kết quả thực nghiệm đáng tin cậy và không bị nhìn trước dữ liệu tương lai, chúng tôi áp dụng kỷ luật..."*

---

<!-- slide -->
## Slide 6: Kiến Trúc Hệ Thống Tổng Thể (Clean Architecture L0-L5)
- **Phân tầng phụ thuộc một chiều:**
  1. `L0 Foundation` (`src/utils/`, `config/`): Config, Seed, Atomic I/O, Provenance.
  2. `L1 Data / Domain` (`src/datasets/`): Ingestion, Validation, Split, Features, Scaling.
  3. `L2 Core / Modeling` (`src/models/`, `src/training/`): Baseline & Core Models, Trainer.
  4. `L3 Serving / Inference` (`src/predict/`): Rollout / FastAPI endpoints.
  5. `L4 Evaluation` (`src/evaluation/`): Metrics & Visualization.
  6. `L5 Entrypoints` (`app.py`, `scripts/`, `notebooks/`, `report/`).

> **Visual Layout:** Sơ đồ phân tầng ngang hoặc dọc với mũi tên phụ thuộc rõ ràng.
> **Presenter Notes:** *"Mã nguồn được tổ chức theo kiến trúc phân tầng Clean Architecture giúp tách biệt dữ liệu, thuật toán và giao diện..."*

---

<!-- slide -->
## Slide 7: Thiết Kế So Sánh & Các Phương Án Đối Chứng (Experimental / Solution Design)
| Nhóm | Ứng viên / Phương án | Vai trò | Kỳ vọng / Đánh đổi |
|---|---|---|---|
| **Baseline** | `<Baseline>` | Mốc neo tối thiểu | Nhanh, dễ diễn giải |
| **Core 1** | `<Core Model / Solution 1>` | Ứng viên chính 1 | <Ưu/nhược điểm> |
| **Core 2** | `<Core Model / Solution 2>` | Ứng viên chính 2 | <Ưu/nhược điểm> |

> **Visual Layout:** Bảng so sánh nổi bật ranh giới giữa Baseline và các phương án lõi.
> **Presenter Notes:** *"Mọi cải tiến chỉ được công nhận khi đối chiếu công bằng trên cùng tập dữ liệu và tiêu chí với mốc Baseline..."*

---

<!-- slide -->
## Slide 8: Bộ Chỉ Số Đo Lường & Tiêu Chí Nghiệm Thu (Metrics & Acceptance)
- **Bộ chỉ số chính:**
  - <Classification: Accuracy, Macro F1, Precision/Recall(TPR)/FPR theo lớp>
  - <Regression / Time-Series: RMSE, MAE, MAPE, R2, Directional Accuracy>
  - <SWE / API: Pass rate, Latency p95/p99, Security/Accessibility gate>
- **Ngưỡng nghiệm thu & Liêm chính:** 100% số liệu trích từ `outputs/published/` hoặc test log thật.

> **Visual Layout:** 4 thẻ Metric Cards kèm ngưỡng mục tiêu.
> **Presenter Notes:** *"Hệ thống không chỉ đánh giá bằng một chỉ số đơn lẻ mà kiểm chứng đồng bộ trên nhiều chiều..."*

---

<!-- slide -->
## Slide 9: Lộ Trình Triển Khai & Quản Trị Rủi Ro (Milestones & Risks)
- **Lộ trình Milestone:** `M0 Bootstrap -> M1 L0 -> M2 L1 Data -> M3 L2 Baseline/Core -> M4 Eval/Tuning -> M5 UI/Publication`
- **Rủi ro & Dự phòng:**
  - *Rủi ro nguồn dữ liệu / API:* Cache snapshot cục bộ kèm SHA256.
  - *Rủi ro Overfitting / Hạ chuẩn:* Early stopping, 1-batch sanity test, `CONSTRAINTS.md`.

> **Visual Layout:** Timeline Milestone kết hợp bảng Risk -> Mitigation 2 cột.
> **Presenter Notes:** *"Dự án được chia thành các milestone kiểm thử độc lập đi kèm phương án dự phòng cho các rủi ro chính..."*

---

<!-- slide -->
## Slide 10: Tóm Tắt & Thảo Luận (Summary & Q&A)
- **3 Điểm chốt chính:**
  1. Bài toán rõ hợp đồng I/O và mục tiêu đo lường được.
  2. Kiến trúc phân tầng sạch, chống rò rỉ và tái lập bằng 1 lệnh.
  3. Đối chiếu khách quan từ artifact thực tế, sẵn sàng mở rộng.
- **Sẵn sàng nhận câu hỏi và góp ý.**

> **Visual Layout:** 3 khối tóm tắt lớn kèm đường dẫn repo / tài liệu sống `walkthrough.md`.
> **Presenter Notes:** *"Xin cảm ơn sự lắng nghe, rất mong nhận được ý kiến góp ý để hoàn thiện bước tiếp theo..."*
