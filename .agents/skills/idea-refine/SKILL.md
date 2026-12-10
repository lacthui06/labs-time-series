---
name: idea-refine
description: Tinh chỉnh ý tưởng thô thành đề xuất dự án phần mềm hoặc nghiên cứu AI/DL khả thi thông qua tư duy phân kỳ và hội tụ, chốt bài toán, nguồn dữ liệu, công nghệ và phạm vi hợp năng lực tính toán.
---

# idea-refine

## 1. Tổng quan

Ý tưởng ban đầu thường rộng, mơ hồ hoặc quá tham vọng so với thời gian, dữ liệu và phần cứng hiện có. Trong phát triển phần mềm, rủi ro lớn nhất là xây một sản phẩm không giải quyết đúng điểm đau thực tế; trong DS/AI, rủi ro lớn nhất là chọn đề tài không có dữ liệu mở sạch hoặc chọn kiến trúc quá nặng gây overfit và tràn VRAM.

Skill này áp dụng quy trình 2 pha: Phân kỳ (Diverge) để mở rộng các góc tiếp cận khả thi và Hội tụ (Converge) để phản biện, lọc bỏ phương án bất khả thi và chốt một đề xuất gọn, thực tế, đo lường được.

Nguyên lý then chốt: một ý tưởng chỉ có giá trị triển khai khi chứng minh được nhu cầu thực, có dữ liệu hoặc tài nguyên truy cập được và khớp với ngân sách thời gian, hạ tầng.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Người dùng mới có chủ đề chung chung ("làm web quản lý", "làm AI dự đoán", "đề tài đồ án / hackathon").
  - Cần mở rộng 2-3 hướng tiếp cận khác nhau trước khi chọn một hướng tối ưu.
  - Cần thẩm định tính khả thi và tìm lỗ hổng (stress-test) cho một ý tưởng kế hoạch hiện có.
- **Điều kiện tiên quyết:**
  - Có lĩnh vực quan tâm hoặc bài toán thô ban đầu từ người dùng.

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Ý tưởng thô, lĩnh vực quan tâm | 2-3 hướng định hình bài toán khả thi kèm ưu/nhược điểm |
| Ràng buộc thời gian, dữ liệu và hạ tầng | Đề xuất nguồn dữ liệu/stack công nghệ và kiến trúc vừa vặn |
| | Phương án hội tụ được người dùng chọn để chuyển sang làm rõ/đặc tả |

## 4. Quy trình chi tiết

### Bước 1: Mở rộng Phân kỳ (Diverge)
Đưa ra 2 đến 3 hướng tiếp cận thực sự khác biệt về góc giải quyết bài toán thay vì chỉ chỉnh sửa bề mặt một ý tưởng. Với SWE: làm rõ đối tượng dùng, nỗi đau cốt lõi và mô hình sản phẩm tối giản (MVP). Với DS/AI: làm rõ modality (Image, Text, Tabular, Time-Series, Audio) và dạng đầu ra (Classification, Regression, Detection, Generation).

### Bước 2: Kiểm chứng Nguồn Dữ liệu & Phụ thuộc
Xác minh nguồn dữ liệu công khai (Kaggle, Hugging Face, UCI, API tài chính có cache) hoặc nguồn tích hợp bên thứ ba. Cảnh báo ngay nếu hướng nào đòi hỏi dữ liệu độc quyền chưa có sẵn, nhãn chưa gán thủ công hoặc API thu phí/giới hạn gắt.

### Bước 3: Thẩm định Phần cứng, Chi phí & Độ phức tạp
Đánh giá tương thích hạ tầng: mô hình có chạy ổn trong ngân sách GPU miễn phí (như Kaggle T4 15GB VRAM) hoặc CPU local không; sản phẩm phần mềm có quá nhiều dịch vụ phức tạp so với quy mô dự án không. Chủ động đề xuất phương án gọn (ví dụ baseline cổ điển, mô hình nhẹ, monolith modular trước microservices).

### Bước 4: Phản biện Giả định (Stress-Test)
Đặt câu hỏi ngược vào từng phương án: điều gì sẽ làm phương án này thất bại trong tuần đầu tiên (ví dụ rò rỉ dữ liệu, cold-start, thiếu lưu lượng người dùng, trễ API)? Loại bỏ phương án rủi ro cao không có đường dự phòng.

### Bước 5: Hội tụ và Chốt Hướng Đi
Trình bày bảng so sánh ngắn gọn các hướng, đề xuất 1 hướng tối ưu kèm tên dự án gợi ý, stack/dataset, baseline và bước nâng cao. Chờ người dùng chốt hướng đi rồi chuyển sang `interview-me` hoặc `spec-driven-development`.

## 5. Deliverables

- Tài liệu tóm tắt 2-3 phương án đã so sánh đánh đổi.
- Phương án đề xuất cuối cùng (tên đề tài, phạm vi, nguồn dữ liệu/stack, baseline, rủi ro chính) được người dùng đồng ý.

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| `using-skills` | `interview-me`, `spec-driven-development` |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Chạy theo độ phức tạp SOTA/Microservices:** Chọn LLM lớn hoặc kiến trúc phân tán cho bài toán nhỏ. Phòng tránh: thẩm định vừa vặn hạ tầng ở Bước 3.
- **Đề tài không có dữ liệu thật:** Phác thảo pipeline xong mới nhận ra không tải được dữ liệu. Phòng tránh: kiểm chứng nguồn ở Bước 2.
- **Chỉ đưa ra 1 phương án duy nhất:** Ép người dùng chấp nhận hướng mặc định. Phòng tránh: luôn tạo tối thiểu 2-3 phương án khác biệt ở Bước 1.

## 8. Definition of Done

- [ ] Đã phân tích tối thiểu 2-3 hướng tiếp cận kèm đánh đổi rõ ràng.
- [ ] Đã kiểm chứng tính sẵn có của dữ liệu, công cụ và giới hạn phần cứng.
- [ ] Người dùng đã chọn và xác nhận phương án cuối trước khi sang đặc tả.

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"Chọn kiến trúc SOTA to nhất cho ấn tượng"* -> **Bác bỏ:** Mô hình quá nặng dễ overfit dữ liệu nhỏ, khó tái lập và vượt quá ngân sách compute.
- [X] *"Ý tưởng hay là được, dữ liệu hay API tính sau"* -> **Bác bỏ:** Thiếu dữ liệu sạch hoặc phụ thuộc API bị chặn là nguyên nhân hàng đầu khiến dự án dừng giữa chừng.
- [X] *"Chỉ có một cách làm đúng cho bài này"* -> **Bác bỏ:** Không so sánh các lựa chọn thì không thể chứng minh phương án đang chọn là tối ưu.
