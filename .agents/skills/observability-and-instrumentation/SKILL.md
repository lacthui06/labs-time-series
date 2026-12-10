---
name: observability-and-instrumentation
description: Thiết kế hệ thống quan sát cho phần mềm và dịch vụ AI bằng structured logging, metrics RED/USE, distributed tracing, cảnh báo theo triệu chứng và runbooks vận hành ngay trong quá trình phát triển.
---

# observability-and-instrumentation

## 1. Tổng quan

Mã nguồn không thể quan sát được là mã nguồn không thể vận hành. Nếu một tính năng được đưa lên môi trường thật mà thiếu telemetry, ngay khi người dùng báo lỗi đầu tiên, đội ngũ kỹ thuật sẽ phải đi đoán mò thay vì truy vấn được chính xác chuyện gì đã xảy ra.

Skill này đưa việc gắn instrumentation đi song song với viết tính năng giống như viết test: xuất phát từ câu hỏi vận hành thực tế, dùng đúng tín hiệu (Log có cấu trúc, Metric RED/USE, Trace liên dịch vụ), gắn Correlation ID và Entry Point thống nhất, tuyệt đối không để lọt secret hoặc tạo bùng nổ nhãn metric.

Nguyên lý then chốt: metrics báo cho bạn biết hệ thống đang gặp sự cố, traces chỉ ra chậm hay gãy ở chặng nào, và structured logs giải thích nguyên nhân cụ thể ở sự kiện đó.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Xây dựng tính năng mới chạy trên production, API endpoint, background job, hàng đợi hoặc tích hợp dịch vụ ngoài.
  - Vừa trải qua một sự cố mất nhiều thời gian điều tra vì thiếu log hoặc thiếu ngữ cảnh.
  - Cần thiết kế cảnh báo (alerting) và tài liệu xử lý sự cố (runbooks).
- **Điều kiện tiên quyết:**
  - Đã xác định luồng nghiệp vụ và điểm giao tiếp hệ thống trong `DESIGN.md`.

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Tính năng hoặc dịch vụ chuẩn bị triển khai | 2-4 câu hỏi vận hành định hướng thiết kế telemetry |
| Các điểm vào hệ thống (API, CLI, scheduler, worker) | Structured JSON logs có `requestId` + `entryPoint`, RED/USE metrics và tracing |
| Ngưỡng SLO / chỉ số cảnh báo | Cảnh báo theo triệu chứng người dùng cảm nhận kèm Runbook tại `docs/engineering/runbooks/` |

## 4. Quy trình chi tiết

### Bước 1: Định nghĩa Câu hỏi Vận hành Trước khi Gắn Log
Viết ra 2 đến 4 câu hỏi cụ thể mà kỹ sư trực sự cố cần trả lời về tính năng này (ví dụ: tỷ lệ suy luận thất bại là bao nhiêu, thất bại vì đầu vào sai hay timeout model, độ trễ p99 tăng ở bước tiền xử lý hay gọi DB). Mọi log, metric và span thêm vào đều phải phục vụ trả lời một trong các câu hỏi này để tránh tạo log rác.

### Bước 2: Thiết kế Structured Logging & Correlation ID
Ghi log dưới dạng JSON có tên sự kiện ổn định (ví dụ `inference_failed`, `payment_retried`) và các trường có cấu trúc thay vì ghép chuỗi văn bản tự do. Sử dụng nhất quán các cấp độ (`error`, `warn`, `info`, `debug`). Sinh hoặc kế thừa `requestId` (Correlation ID) ngay tại biên và truyền xuyên qua toàn bộ hàm con, hàng đợi và outbound call. Nếu nhiều điểm vào cùng ghi về một luồng log (scheduler, webhook, CLI), gắn thêm trường định danh `entryPoint` ngay tại nơi khởi chạy. Tuyệt đối cho phép theo danh sách trường an toàn (allowlist), không ghi mật khẩu, token, PII hay toàn bộ body nhạy cảm vào log.

### Bước 3: Đo Metrics Theo Chuẩn RED / USE (Kiểm soát Cardinality)
Với dịch vụ xử lý request: gắn **RED** (`Rate` lưu lượng, `Errors` tỷ lệ lỗi, `Duration` phân bố độ trễ theo histogram để đọc p50/p95/p99, không dùng giá trị trung bình). Với tài nguyên (DB pool, GPU VRAM, hàng đợi): gắn **USE** (`Utilization`, `Saturation`, `Errors`). Giữ tập nhãn (labels) cố định và nhỏ (ví dụ `route_template`, `status_class` như `2xx`/`5xx`); tuyệt đối không đưa `user_id`, URL đầy đủ, `request_id` hay thông báo lỗi thô vào nhãn metric để tránh làm sập hệ thống giám sát vì cardinality bomb.

### Bước 4: Gắn Distributed Tracing & Cảnh báo Theo Triệu chứng
Dùng chuẩn trung lập OpenTelemetry để tự động nối trace qua HTTP/DB/queue và chỉ tạo span thủ công quanh các bước xử lý nghiệp vụ hoặc inference quan trọng. Thiết kế cảnh báo dựa trên **triệu chứng người dùng chịu ảnh hưởng** (tỷ lệ lỗi > 1% trong 5 phút, p99 latency > ngưỡng SLO) thay vì cảnh báo nguyên nhân thô (CPU 85%). Giới hạn 2 mức độ nghiêm trọng (`page` cần xử lý ngay, `ticket` xử lý trong tuần) và mọi cảnh báo bắt buộc trỏ tới một Runbook ngắn gọn (nghĩa là gì, truy vấn kiểm tra đầu tiên, đường leo thang xử lý).

### Bước 5: Tự Kiểm chứng Telemetry Thực tế
Chủ động kích hoạt một luồng thành công và một lỗi giả lập ở staging để mở log kiểm tra xem có tìm được trọn vẹn vết qua `requestId` không, metric lên đúng nhãn không, span không bị đứt quãng và cảnh báo gửi đúng kênh không.

## 5. Deliverables

- Logger có cấu trúc + cơ chế truyền `requestId` và `entryPoint` trong `src/utils/logging_utils.py`.
- Định nghĩa RED/USE metrics và tracing cho các đường chạy chính.
- Cảnh báo gắn với ngưỡng SLO và file runbook tối giản trong `docs/engineering/runbooks/`.

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| `incremental-implementation`, `api-and-interface-design`, `security-and-hardening` | `shipping-and-launch`, `debugging-and-error-recovery` |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Log ghép chuỗi tự do thiếu Correlation ID:** Không lọc hay truy vết được một phiên lỗi giữa hàng nghìn dòng log xen kẽ. Phòng tránh: bắt buộc structured JSON + `requestId` ở Bước 2.
- **Đưa `user_id` hoặc `request_id` vào nhãn Metric:** Tạo hàng triệu chuỗi thời gian làm tràn bộ nhớ hệ thống metric. Phòng tránh: chỉ dùng nhãn thuộc tập hữu hạn cố định ở Bước 3.
- **Lọt token hoặc PII vào log:** Biến đường telemetry thành điểm rò rỉ bảo mật. Phòng tránh: lọc theo allowlist trường an toàn.

## 8. Definition of Done

- [ ] Đã viết rõ câu hỏi vận hành cần trả lời cho tính năng mới.
- [ ] Log xuất ở dạng có cấu trúc kèm `requestId` (và `entryPoint` nếu có nhiều điểm vào), không lộ secret/PII.
- [ ] Đã đo RED/USE metrics bằng histogram (p95/p99) với tập nhãn giới hạn.
- [ ] Cảnh báo bám triệu chứng và liên kết tới runbook cụ thể, đã kiểm chứng thực tế trên staging/local.

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"Làm tính năng chạy xong hết rồi gắn log sau"* -> **Bác bỏ:** "Sau" thường là sau sự cố đầu tiên mất hàng giờ tìm nguyên nhân vì thiếu dữ liệu.
- [X] *"Dùng `print()` hay `console.log()` đơn giản là đủ xem rồi"* -> **Bác bỏ:** Văn bản tự do không thể truy vấn, gom nhóm hay tạo cảnh báo chính xác khi lưu lượng tăng.
- [X] *"Đưa nhiều nhãn chi tiết vào metric để sau này dễ lọc"* -> **Bác bỏ:** Các chiều định danh vô hạn thuộc về log và trace; đưa vào metric sẽ làm nổ cardinality.
