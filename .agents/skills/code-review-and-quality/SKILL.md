---
name: code-review-and-quality
description: Tiến hành rà soát mã nguồn đa trục (Tính đúng đắn, Tính dễ đọc, Kiến trúc, Bảo mật, Hiệu năng) kèm kiểm tra kỷ luật dependency và độ lớn thay đổi trước khi merge hoặc chốt milestone.
---

# code-review-and-quality

## 1. Tổng quan

Mã nguồn chạy qua test chưa chắc đã là mã nguồn tốt: test không tự động phát hiện kiến trúc bị kéo lệch, logic nghiệp vụ rò rỉ vào tầng dùng chung, lỗ hổng bảo mật ở biên, hoặc thay đổi quá lớn không thể bảo trì.

Skill này cung cấp bộ khung rà soát 5 trục (Correctness, Readability & Simplicity, Architecture, Security, Performance), phân loại mức độ nhận xét rõ ràng (`Critical`, `Required`, `Optional`, `Nit`) và hướng dẫn xử lý cấu trúc thay vì chỉ chỉ trích bề mặt.

Nguyên lý then chốt: mục tiêu review là nâng sức khỏe tổng thể của codebase lên theo từng thay đổi; phản biện trung thực, có dẫn chứng định lượng và luôn đi kèm giải pháp cấu trúc cụ thể.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Chuẩn bị merge nhánh tính năng hoặc chốt hoàn thành một milestone.
  - Đánh giá diff do agent khác, lập trình viên khác hoặc chính mình vừa viết.
  - Cần kiểm tra chất lượng trước khi đưa code notebook vào `src/` hoặc nâng cấp dependency.
- **Điều kiện tiên quyết:**
  - Có diff thay đổi rõ ràng, spec/task tương ứng và kết quả chạy test/build.

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Diff mã nguồn, danh sách file thay đổi và spec liên quan | Danh sách phát hiện phân loại theo mức độ (`Critical`, `Required`, `Optional`, `Nit`) |
| Kết quả chạy test và công cụ check từ `CONSTRAINTS.md` | Đề xuất tái cấu trúc cụ thể cho từng vấn đề kiến trúc |
| | Phán quyết cuối: Approve hoặc Request changes |

## 4. Quy trình chi tiết

### Bước 1: Đọc Ngữ cảnh và Review Tests Trước
Xác định thay đổi này nhằm thực hiện mục tiêu nào trong `DEFINE.md`/`DESIGN.md`. Đọc các bài test trước để kiểm tra xem test có kiểm thử hành vi và trường hợp biên thực sự không, hay có dấu hiệu xóa assertion, skip test hoặc mock quá mức. Có thể thử đảo ngược một điều kiện logic cục bộ rồi hoàn tác để kiểm tra xem test có phát hiện được lỗi không.

### Bước 2: Đánh giá theo 5 Trục Chất lượng
Rà soát từng file theo 5 trục: (1) **Correctness**: khớp spec, xử lý null/rỗng/biên, đường lỗi, off-by-one, không race condition; (2) **Readability & Simplicity**: đặt tên rõ nghĩa, luồng thẳng ít lồng nhau, không code thừa hay abstraction vô ích, không có dead code (`_unused`, shim cũ); (3) **Architecture**: tuân thủ phụ thuộc một chiều trong `DESIGN.md`, không rò rỉ logic riêng của 1 feature vào module dùng chung, không lặp lại helper sẵn có, kiểu dữ liệu biên tường minh thay vì ép kiểu/fallback im lặng; (4) **Security**: validate input tại biên, không SQL concatenation/XSS, kiểm tra phân quyền, không lộ secret/PII, xem dữ liệu ngoài là untrusted; (5) **Performance**: không N+1 query, không truy vấn không giới hạn/không phân trang, không cấp phát đối tượng lớn trong hot path.

### Bước 3: Kiểm soát Quy mô Diff & Tính Nhất quán Cấu trúc
Kiểm tra độ lớn diff (lý tưởng ~100-300 dòng cho 1 thay đổi logic; nếu chạm ~1000 dòng cần tách nhỏ theo vertical slice hoặc horizontal layer) và kích thước file (cân nhắc tách helper trước khi nhồi thêm vào file sắp vượt ~1000 dòng). Tách biệt commit refactor với commit thêm tính năng. Với các vấn đề cấu trúc, đề xuất giải pháp cụ thể: gom chuỗi `if/elif` lặp lại thành bảng mapping/dispatcher, tách điều phối khỏi logic nghiệp vụ, tái sử dụng helper chuẩn, xóa wrapper trung gian vô dụng.

### Bước 4: Kiểm soát Kỷ luật Dependencies
Trước khi duyệt thêm thư viện mới: xác minh thư viện chuẩn hoặc stack sẵn có có làm được không, kiểm tra bảo trì, license và lỗ hổng bảo mật (`pip-audit` / `npm audit`). Khi nâng cấp dependency: đọc changelog/migration notes (không chỉ nhìn số version), ưu tiên tách riêng từng package dễ revert, kiểm tra lockfile diff và không sửa tay lockfile.

### Bước 5: Phân loại Phát hiện & Xác minh Bàn giao
Gắn nhãn tường minh để tránh lãng phí thời gian vào tiểu tiết: **Critical** (chặn merge: bảo mật, mất dữ liệu, leakage, sai logic nặng), **Required** (bắt buộc sửa), **Optional/Consider** (nên cân nhắc), **Nit** (tùy chọn về style). Không rubber-stamp "LGTM" thiếu kiểm chứng; không chấp nhận lời hứa "sửa sau" cho vấn đề đang tạo nợ kỹ thuật trực tiếp.

## 5. Deliverables

- Báo cáo review có cấu trúc theo 5 trục với mức độ ưu tiên rõ ràng.
- Danh sách dead code cần xác nhận trước khi xóa (nếu phát hiện).
- Quyết định Approve hoặc Request changes kèm điều kiện kiểm chứng lại.

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| `incremental-implementation`, `test-driven-development` | `code-simplification`, `version-control-and-artifacts`, `shipping-and-launch` |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Chỉ kiểm tra test pass mà bỏ qua 4 trục còn lại:** Code vẫn dính lỗ hổng bảo mật, coupling chéo hoặc N+1 query. Phòng tránh: đi đủ 5 trục ở Bước 2.
- **Sa đà bắt lỗi vặt (Nitpicking) bỏ sót lỗi kiến trúc:** Liệt kê 10 lỗi format trong khi bỏ qua hàm 300 dòng trùng lặp logic. Phòng tránh: đặt vấn đề Correctness, Security và Architecture lên đầu.
- **Sửa refactor không giảm độ phức tạp mà chỉ dời chỗ:** Di chuyển logic sang file khác nhưng số khái niệm người đọc phải nhớ vẫn giữ nguyên. Phòng tránh: ưu tiên cách làm giảm số nhánh và lớp trung gian.

## 8. Definition of Done

- [ ] Mọi phát hiện Critical và Required đều đã được xử lý và kiểm chứng lại.
- [ ] Bộ test, lint, type check và floor guard trong `CONSTRAINTS.md` đều pass.
- [ ] Thay đổi dependency mới hoặc nâng cấp đã rà changelog và kiểm tra an toàn.
- [ ] Kết quả review phản ánh đúng thực tế code và log chạy mới nhất.

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"Code chạy qua hết test rồi, khỏi review kỹ"* -> **Bác bỏ:** Test không phát hiện được lỗi kiến trúc, N+1 query, secret lọt vào log hay lỗ hổng phân quyền.
- [X] *"Đoạn này hơi rối nhưng để đợt sau dọn"* -> **Bác bỏ:** Nợ kỹ thuật hiếm khi được quay lại dọn; chi phí sửa ngay lúc diff còn mới rẻ hơn nhiều.
- [X] *"Chỉ thêm một nhánh if nhỏ vào hàm cũ cho nhanh"* -> **Bác bỏ:** Nhồi thêm nhánh điều kiện vào luồng không liên quan làm phình hàm và tăng rủi ro gãy tính năng khác.
