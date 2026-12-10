---
name: using-skills
description: Điều phối và định tuyến mọi tác vụ phát triển phần mềm và Data Science hoặc Deep Learning tới đúng skill chuyên biệt, playbook kỹ thuật và bộ hành vi cốt lõi của AI Agent.
---

# using-skills

## 1. Tổng quan

Skill này đóng vai trò nhạc trưởng tổng thể (master orchestrator) hợp nhất giữa kỷ luật kỹ thuật phần mềm chuyên nghiệp và quy trình thực nghiệm Data Science / Deep Learning. Nó là điểm vào đầu tiên của mọi phiên làm việc, chịu trách nhiệm phân loại bản chất bài toán, áp đặt 6 nguyên tắc hành vi bất biến của agent và định tuyến công việc theo đúng chuỗi quy trình.

Điểm cốt lõi của việc điều phối là không để agent hành động theo phản xạ viết code ngay khi nhận yêu cầu. Một tác vụ SWE (Web, API, CLI, Database) cần đặc tả giao diện, lát cắt dọc và kiểm thử biên; một tác vụ DS/AI (CV, NLP, Tabular, Time-Series) cần khóa ranh giới chống rò rỉ, playbook EDA/Feature Engineering và chốt chặn 1-batch sanity overfit.

Nguyên lý then chốt: phân loại đúng ngay từ đầu và áp đặt kỷ luật hành vi xuyên suốt giúp ngăn ngừa làm lại hàng giờ ở các bước phía sau.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Bắt đầu một phiên làm việc mới trên dự án bất kỳ.
  - Nhận yêu cầu xây dựng tính năng mới, thiết kế hệ thống, sửa lỗi hoặc triển khai bài toán ML/DL mới.
  - Có sự nhập nhằng giữa nhiều hướng tiếp cận hoặc chưa biết bước tiếp theo cần làm gì.
- **Điều kiện tiên quyết:**
  - Có quyền truy cập vào `.agents/AGENTS.md`, `.agents/skills/INDEX.md`, `DEFINE.md`, `DESIGN.md`, `CONSTRAINTS.md` và `walkthrough.md`.

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Yêu cầu của người dùng và bối cảnh repo hiện tại | Bản phân loại bài toán (SWE / Web / API hay DS / ML / DL theo modality) |
| Trạng thái tiến độ trong `plan-progress.status.md` | Chuỗi skill và playbook `docs/` cần kích hoạt theo thứ tự |
| Danh sách giả định chưa kiểm chứng | Tuyên bố giả định rõ ràng gửi người dùng trước khi code |

## 4. Quy trình chi tiết

### Bước 1: Áp đặt 6 Hành vi Vận hành Cốt lõi
Trước khi chọn skill, mọi hành động phải tuân thủ 6 nguyên tắc không thương lượng: (1) Nêu rõ giả định (Surface Assumptions) thay vì âm thầm tự điền yêu cầu mơ hồ; (2) Quản lý mâu thuẫn chủ động (Manage Confusion) — dừng lại hỏi khi `DEFINE.md`, `DESIGN.md` và code xung đột; (3) Phản biện kỹ thuật trung thực (Push Back) khi thấy thiết kế có rủi ro đo lường được; (4) Giữ giải pháp tối giản (Enforce Simplicity); (5) Giữ kỷ luật phạm vi (Scope Discipline) — không sửa code hoặc xóa comment ngoài nhiệm vụ; (6) Kiểm chứng bằng bằng chứng thực tế (Verify, Don't Assume).

### Bước 2: Phân loại Tác vụ và Modality
Đọc `.agents/skills/INDEX.md` để phân loại yêu cầu vào một hoặc kết hợp các nhánh: nhánh Khởi tạo và Đặc tả nếu yêu cầu chưa rõ; nhánh SWE/Web/API/Ops nếu xây dựng dịch vụ, giao diện hoặc hạ tầng; nhánh DS/AI theo đúng modality (`docs/eda.md` và `docs/feature.md` cho Tabular, `docs/eda-image.md` và `docs/feature-image.md` cho Computer Vision, `docs/time_series.md` và `time-series-dl-pipeline` cho chuỗi thời gian, `docs/dl_flow.md`, `docs/dl_data.md` và `docs/dl_training.md` cho Deep Learning).

### Bước 3: Điều phối Chuỗi Skill theo Vòng đời
Xếp thứ tự thực thi qua các chặng chuẩn: Khởi tạo (`idea-refine`, `interview-me`) -> Đặc tả và Ràng buộc (`spec-driven-development`, `constraint-driven-development`) -> Kế hoạch (`planning-and-task-breakdown`) -> Triển khai và Kiểm thử (`context-engineering`, `source-driven-development`, `incremental-implementation`, `test-driven-development`, `environment-and-reproducibility`) -> Chẩn đoán và Kiểm toán (`debugging-and-error-recovery`, `doubt-driven-development`) -> Tối ưu, Giao diện, Bảo mật (`performance-optimization`, `api-and-interface-design`, `frontend-ui-engineering`, `security-and-hardening`, `observability-and-instrumentation`) -> Thực thi từ xa và CI (`kaggle-remote-execution`, `ci-cd-and-automation`, `browser-testing-with-devtools`) -> Rà soát, Ghi vết và Bàn giao (`code-review-and-quality`, `code-simplification`, `version-control-and-artifacts`, `walkthrough-and-experiment-tracking`, `documentation-and-adrs`, `deprecation-and-migration`, `shipping-and-launch`). Với tác vụ sửa lỗi nhỏ, rút gọn về chuỗi `debugging-and-error-recovery` -> `test-driven-development` -> `code-review-and-quality`.

### Bước 4: Chọn Môi trường Thực thi Phù hợp
Đánh giá workload và ngân sách để chọn chạy cục bộ (CPU/GPU) hoặc môi trường từ xa (Kaggle GPU, CI runner). Không tự ép chuyển sang Kaggle nếu local đủ đáp ứng; chỉ kích hoạt `kaggle-remote-execution` khi thực sự chạy trên Kaggle.

### Bước 5: Áp đặt Cổng Checklist Chuyển Giai đoạn
Đối chiếu với `.agents/checklists/` tại mỗi điểm mốc: `project_bootstrap.md` khi tạo dự án hoặc module mới, `pre_remote_gpu.md` trước khi đẩy job lên GPU từ xa, `pre_commit.md` trước mỗi lần commit, và `pre_release_or_submission.md` trước khi phát hành hoặc nộp bài.

## 5. Deliverables

- Phân loại đúng nhánh bài toán, modality và playbook tham chiếu.
- Danh sách giả định rõ ràng nếu đề bài còn điểm mở.
- Chuỗi skill thực thi được kích hoạt theo đúng thứ tự.
- Tài liệu sống `walkthrough.md`, `DEFINE.md`, `DESIGN.md` và `plan-progress.status.md` được cập nhật đồng bộ.

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| Không có (điểm vào đầu phiên) | `interview-me`, `idea-refine`, `spec-driven-development`, `context-engineering` |
| `version-control-and-artifacts` hoặc `shipping-and-launch` (hoàn tất chu kỳ) | Phiên làm việc tiếp theo |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Âm thầm đoán yêu cầu mơ hồ:** Tự chọn một phương án khi spec còn thiếu. Phòng tránh: dừng lại và nêu danh sách giả định ngay ở Bước 1.
- **Định tuyến sai modality hoặc bỏ qua playbook:** Áp dụng xử lý dữ liệu bảng cho chuỗi thời gian hoặc ảnh. Phòng tránh: đối chiếu bước phân loại với `INDEX.md` trước khi thiết kế.
- **Phạm vi phình to ngoài kiểm soát:** Tiện tay sửa code hoặc xóa comment không liên quan. Phòng tránh: tuân thủ Scope Discipline.
- **Bỏ qua bước kiểm chứng cuối:** Báo hoàn thành chỉ vì đọc code thấy hợp lý. Phòng tránh: chỉ xác nhận sau khi có kết quả chạy thực tế.

## 8. Definition of Done

- [ ] Đã phân loại đúng loại dự án (SWE / DS-AI) và playbook kỹ thuật tương ứng.
- [ ] Mọi điểm mơ hồ hoặc xung đột tài liệu đã được làm rõ trước khi code.
- [ ] Chuỗi skill áp dụng đã được thực hiện đủ các bước kiểm chứng bắt buộc.
- [ ] Đã qua checklist cổng chuyển giai đoạn tương ứng trong `.agents/checklists/`.

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"Yêu cầu đơn giản, nhảy thẳng vào viết code cho nhanh"* -> **Bác bỏ:** Bỏ qua phân loại và đặc tả dễ dẫn đến sai kiến trúc, rò rỉ dữ liệu hoặc vi phạm hợp đồng I/O.
- [X] *"Đọc hiểu ngầm ý người dùng là được, không cần hỏi lại"* -> **Bác bỏ:** Giả định sai ngay từ đầu là nguồn gây lãng phí lớn nhất khi làm lại toàn bộ giải pháp.
- [X] *"Code xong thấy chạy được rồi, không cần chạy lại checklist"* -> **Bác bỏ:** Checklist chặn các lỗi tốn kém như lộ secret, thiếu tái lập hoặc quên kiểm chứng boundary.
