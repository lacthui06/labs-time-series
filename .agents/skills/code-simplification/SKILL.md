---
name: code-simplification
description: Refactor và tinh gọn mã nguồn phần mềm lẫn Data Science hoặc Deep Learning mà không làm thay đổi hành vi, chuyển code notebook khám phá thành Python module sạch trong src/ và xóa dead code hoặc generator thừa.
---

# code-simplification

## 1. Tổng quan

Sau giai đoạn thử nghiệm nhanh trên notebook hoặc triển khai gấp nhiều tính năng, codebase thường tích tụ biến toàn cục, hằng số hard-code, logic tiền xử lý trùng lặp giữa train và inference, các hàm quá dài hoặc script sinh code thừa tạo ra hai nguồn sự thật.

Skill này thực hiện đơn giản hóa và module hóa mã nguồn mà giữ nguyên tuyệt đối hành vi đầu ra: giảm số khái niệm người đọc phải ghi nhớ, tách rõ orchestration khỏi logic thuần, tập trung hóa cấu hình và áp đặt chính sách notebook tối giản (code ngắn gọi `src/`, hiển thị đủ output).

Nguyên lý then chốt: đơn giản hóa để tăng tính dễ đọc, dễ test và loại bỏ train/serve skew, với ràng buộc bất biến là kết quả kiểm thử và metric với seed cố định không thay đổi sau refactor.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Cần tách logic xử lý từ Jupyter Notebook khám phá sang gói Python sạch trong `src/`.
  - Code có nhiều nhánh lồng nhau sâu, biến toàn cục, đường dẫn/hyperparameter hard-code hoặc hàm quá dài khó đọc.
  - Phát hiện logic tiền xử lý bị viết lặp ở cả pipeline train và script inference/app.
  - Còn tồn tại các script generator/scaffolder dùng một lần sau khi file đích đã được sinh và kiểm chứng.
- **Điều kiện tiên quyết:**
  - Hệ thống hiện tại đang chạy đúng và có bộ test hoặc kết quả chuẩn với seed cố định để làm mốc đối chiếu.

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Codebase hoặc notebook đang hoạt động nhưng phức tạp/trùng lặp | Module Python sạch trong `src/` với hàm thuần, type hint và docstring rõ shape |
| Danh sách tham số rải rác và script tạm | Cấu hình tập trung trong `config/` và dọn bỏ script/dead code thừa (có xác nhận) |
| Kết quả benchmark/test trước khi refactor | Bằng chứng toàn bộ test và kết quả khớp 100% sau refactor |

## 4. Quy trình chi tiết

### Bước 1: Ghi nhận Mốc Đối chiếu Trước Refactor
Chạy bộ test (`pytest`) và/hoặc lưu nhanh giá trị loss, metric với seed cố định trước khi sửa một dòng nào. Không bao giờ vừa sửa tính năng mới vừa refactor cấu trúc trong cùng một lượt.

### Bước 2: Tập trung hóa Cấu hình & Loại bỏ Biến toàn cục
Chuyển mọi hằng số, đường dẫn, siêu tham số đang rải rác vào `config/default_config.yaml` và dataclass cấu hình trong `src/utils/config.py`. Chuyển các đoạn script phụ thuộc biến toàn cục thành hàm thuần nhận tham số tường minh (nhận DataFrame/Config, trả về kết quả mới không đột biến ngầm).

### Bước 3: Thống nhất Một Nguồn Chân lý Tiền xử lý & Tách Lớp Sạch
Gom toàn bộ logic biến đổi đặc trưng, scaling, tokenization vào đúng phân hệ sở hữu trong `src/datasets/` để cả training, evaluation và app/API dùng chung một hàm duy nhất, triệt tiêu hoàn toàn train/serve skew. Làm phẳng các vòng lồng nhau sâu bằng early return và tách các hàm dài thành helper đơn nhiệm.

### Bước 4: Chuẩn hóa Notebook (Code Tối thiểu, Output Tối đa)
Với các dự án có Jupyter Notebook: giữ cell markdown tiếng Việt có dấu đầy đủ giải thích; mỗi cell code chỉ nên dài 3-8 dòng gọi hàm từ `src/` (nếu vượt ~20 dòng có vòng lặp là dấu hiệu logic nằm sai chỗ). Mọi cell tính toán/vẽ hình phải hiển thị bảng hoặc gọi `plt.show()` trực tiếp để phục vụ chế độ đọc offline.

### Bước 5: Rà soát Dead Code, Generator Thừa & Chính sách Không Emoji
Liệt kê import thừa, biến không dùng, nhánh code chết để xóa sạch (hỏi xác nhận nếu không chắc có còn nơi nào gọi ngoài repo). Với script dùng một lần chỉ để sinh ra notebook/HTML đã hoàn thành và đã nằm trong Git, xóa bỏ nếu output sẽ không được tái sinh định kỳ (hoặc đánh dấu rõ output là generated không sửa tay nếu giữ generator). Đảm bảo 0 emoji/icon trong toàn bộ code, log và markdown.

### Bước 6: Bổ sung Type Hint, Docstring Shape & Xác minh Bất biến Hành vi
Thêm type annotation và docstring nêu rõ shape tensor hoặc hợp đồng I/O. Chạy lại toàn bộ test suite và đối chiếu metric trước/sau refactor với cùng seed cố định để chứng minh hành vi được bảo toàn nguyên vẹn.

## 5. Deliverables

- Mã nguồn gọn, phẳng, module hóa đúng phân tầng `DESIGN.md`.
- Một nguồn tiền xử lý duy nhất giữa train và inference.
- Notebook sạch (nếu dùng), không còn dead code và 0 emoji.
- Bằng chứng kết quả test và metric giữ nguyên trước/sau refactor.

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| `code-review-and-quality`, `planning-and-task-breakdown`, `debugging-and-error-recovery` | `api-and-interface-design`, `version-control-and-artifacts`, `documentation-and-adrs` |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Refactor làm lệch kết quả âm thầm:** Thay đổi thứ tự phép toán, làm mất seed hoặc đổi mặc định tham số khi tách hàm. Phòng tránh: đối chiếu kết quả trước/sau với cùng seed ở Bước 6.
- **Tạo abstraction phức tạp hơn code gốc:** Tách thành quá nhiều class/wrapper không cần thiết. Phòng tránh: chỉ giữ cấu trúc giảm số khái niệm phải theo dõi.
- **Giữ hai nguồn sự thật giữa generator và file đích:** Sửa tay notebook rồi lần sau chạy generator ghi đè mất. Phòng tránh: xử lý dứt điểm ở Bước 5.

## 8. Definition of Done

- [ ] Toàn bộ hằng số, siêu tham số và đường dẫn đã tập trung trong `config/`.
- [ ] Không còn biến toàn cục rải rác hoặc logic tiền xử lý trùng lặp.
- [ ] Các hàm public có type hint và docstring rõ ràng.
- [ ] Không còn emoji, dead code hoặc script sinh code mồ côi.
- [ ] Bộ test pass 100% và metric với seed cố định khớp hoàn toàn với mốc trước refactor.

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"Code chạy được rồi, dọn lại dễ sinh lỗi mới lắm"* -> **Bác bỏ:** Code rối làm tăng chi phí bảo trì và dễ gây bug khi thêm tính năng; có test và seed đối chiếu sẽ kiểm soát an toàn rủi ro refactor.
- [X] *"Viết riêng đoạn tiền xử lý ngắn trong app.py cho tiện"* -> **Bác bỏ:** Hai bản tiền xử lý khác nhau là nguồn gốc phổ biến nhất của lỗi sai lệch dự đoán khi triển khai thật.
- [X] *"Viết tiếng Việt không dấu trong notebook cho khỏi lỗi font"* -> **Bác bỏ:** Phải giữ tiếng Việt có dấu đầy đủ ở phần giải thích; lỗi encoding terminal phải xử lý bằng UTF-8 và tránh emoji.
