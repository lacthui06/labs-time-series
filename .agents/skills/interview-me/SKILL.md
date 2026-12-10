---
name: interview-me
description: Phỏng vấn có cấu trúc từng câu hỏi một nhằm làm rõ ý định thực sự của người dùng, người dùng mục tiêu, đặc điểm dữ liệu, metric đánh giá và ràng buộc hệ thống trước khi lập kế hoạch hoặc viết code.
---

# interview-me

## 1. Tổng quan

Hiểu sai yêu cầu ngay từ đầu là nguyên nhân tốn kém nhất dẫn đến việc phải viết lại toàn bộ hệ thống hoặc pipeline thực nghiệm. Người dùng thường nêu giải pháp bề mặt thay vì bài toán gốc, hoặc bỏ sót những chiều thiết kế sống còn như phân bố lớp, mức độ trễ chấp nhận, hay tiêu chí thất bại.

Skill này giúp AI Agent đóng vai người dẫn dắt kỹ thuật (Tech Lead / Lead Data Scientist), đặt từng câu hỏi tập trung để khai thác đúng bản chất nhu cầu cho đến khi đạt độ rõ khoảng 95% về ý định và ràng buộc, thay vì tự ý điền vào chỗ trống bằng giả định chủ quan.

Nguyên lý then chốt: mỗi câu hỏi phải nhắm vào một quyết định thiết kế cụ thể, hỏi tuần tự từng bước và dừng ngay khi đủ dữ liệu để viết đặc tả.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Yêu cầu ban đầu còn mơ hồ, thiếu đối tượng sử dụng, thiếu lý do cấp thiết hoặc thiếu tiêu chí thành công.
  - Chưa rõ schema dữ liệu, tỷ lệ mất cân bằng lớp, chân trời dự báo hay metric đánh giá.
  - Người dùng yêu cầu rõ ràng phỏng vấn hoặc phản biện thiết kế trước khi chốt kế hoạch.
  - Sau khi `idea-refine` chốt hướng sơ bộ nhưng vẫn thiếu thông số triển khai.
- **Điều kiện tiên quyết:**
  - Có ít nhất chủ đề hoặc lĩnh vực sơ bộ và người dùng sẵn sàng phản hồi.

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Yêu cầu thô hoặc ý tưởng chưa đầy đủ | Bản tóm tắt yêu cầu đã khóa (Mục tiêu, Người dùng, Dữ liệu/Schema, Metric/Ràng buộc) |
| Bối cảnh dự án và hạ tầng hiện có | Danh sách giả định đã được người dùng xác nhận |

## 4. Quy trình chi tiết

### Bước 1: Kiểm kê Chiều thông tin Còn thiếu
Đọc toàn bộ yêu cầu và file sẵn có trước. Chỉ xác định các chiều thực sự thiếu và ảnh hưởng trực tiếp tới thiết kế kiến trúc: đối với SWE là người dùng mục tiêu, luồng nghiệp vụ cốt lõi, phạm vi v1 so với sau này, yêu cầu bảo mật/hiệu năng/tích hợp; đối với DS/AI là nguồn và chất lượng dataset, phân bố lớp hoặc tính dừng của chuỗi, metric chính cùng chi phí sai số (FP so với FN), và ngân sách compute (local CPU/GPU hay Kaggle). Không hỏi lại thông tin đã có sẵn trong tài liệu.

### Bước 2: Đặt Từng câu Hỏi theo Độ ưu tiên
Hỏi đúng một câu hỏi trọng tâm trong mỗi lượt trao đổi (hoặc nhóm tối đa 2-3 lựa chọn rõ ràng theo dạng trắc nghiệm để người dùng chọn nhanh). Bắt đầu từ câu hỏi có tác động kiến trúc lớn nhất (ví dụ mục tiêu nghiệp vụ, chiến lược chia tập hoặc metric). Không dồn một danh sách 10 câu hỏi gây quá tải.

### Bước 3: Đào sâu Phản biện Tác động Kỹ thuật
Khi câu trả lời của người dùng ẩn chứa đánh đổi (ví dụ chọn Accuracy cho bài toán mất cân bằng, chọn lookback quá dài trên chuỗi ngắn, hoặc yêu cầu thời gian thực với ngân sách thấp), chỉ rõ hệ quả kỹ thuật bằng ví dụ cụ thể và gợi ý phương án an toàn hơn.

### Bước 4: Đạt Ngưỡng 95% và Chốt Bản Tóm tắt
Ngay khi đã đủ thông tin cốt lõi để thiết kế mà không phải đoán mò, dừng hỏi các chi tiết nhỏ có thể quyết định lúc triển khai. Trình bày bản tóm tắt rõ ràng gồm mục tiêu, phạm vi trong/ngoài, hợp đồng I/O, metric, hạ tầng và đề nghị người dùng xác nhận để chuyển sang `spec-driven-development`.

## 5. Deliverables

- Bản tóm tắt yêu cầu đã xác nhận (ghi vào Section 2 của `DESCRIPTION.md` và Mục 1.0 của `walkthrough.md` hoặc `DEFINE.md`).
- Danh sách ranh giới phạm vi (trong scope và ngoài scope).

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| `using-skills`, `idea-refine` | `spec-driven-development`, `constraint-driven-development` |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Hỏi dồn dập quá nhiều câu:** Người dùng trả lời qua loa, bỏ sót ý quan trọng. Phòng tránh: hỏi từng câu một ưu tiên cao nhất.
- **Hỏi những thứ đọc file là biết:** Hỏi về stack hoặc thư viện khi repo đã có `requirements.txt` hoặc `package.json`. Phòng tránh: kiểm tra repo trước khi hỏi.
- **Sa đà tiểu tiết UI/biến số sớm:** Hỏi màu nút bấm khi còn chưa chốt luồng nghiệp vụ hoặc dữ liệu đầu vào. Phòng tránh: bám các chiều ảnh hưởng kiến trúc.

## 8. Definition of Done

- [ ] Đã kiểm tra tài liệu sẵn có trước khi đặt câu hỏi.
- [ ] Đã làm rõ được mục tiêu, người dùng, dữ liệu/hợp đồng I/O, metric và ràng buộc hạ tầng.
- [ ] Đã gửi bản tóm tắt cuối và nhận được xác nhận từ người dùng trước khi viết spec/code.

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"Hỏi mất thời gian, cứ đoán theo thông lệ chung rồi làm"* -> **Bác bỏ:** Đoán sai mục tiêu hoặc metric buộc phải đập đi làm lại toàn bộ ở giai đoạn sau.
- [X] *"Gộp hết 8 câu hỏi vào một lượt cho nhanh"* -> **Bác bỏ:** Câu hỏi dồn dập làm giảm chất lượng câu trả lời và dễ bỏ sót ràng buộc quan trọng.
- [X] *"Phải hỏi xong 100% từng biến mới được bắt đầu"* -> **Bác bỏ:** Chốt ở mức 95% quyết định kiến trúc là đủ; các chi tiết cài đặt xử lý khi triển khai.
