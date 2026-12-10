---
name: constraint-driven-development
description: Thiết lập hợp đồng tiêu chuẩn chất lượng bằng số liệu đo lường được trong CONSTRAINTS.md và ngăn chặn mọi hành vi âm thầm hạ chuẩn như skip test, chèn comment bỏ qua lỗi hay sửa giảm ngưỡng.
---

# constraint-driven-development

## 1. Tổng quan

Các quy tắc viết bằng văn xuôi dễ bị lãng quên hoặc bị agent tự ý nới lỏng khi gặp test đỏ hoặc check báo lỗi. Khi AI sinh mã nguồn với tốc độ cao, việc kiểm soát chất lượng phải chuyển từ đọc từng dòng sang các chốt chặn cơ học có con số cụ thể và lệnh kiểm tra tự động.

Skill này biến tiêu chuẩn chất lượng của dự án thành hợp đồng văn bản tại `CONSTRAINTS.md`, gồm 2 tầng: Tầng sàn mặc định (Floor — không cần cài đặt vẫn chặn được skip test, stub rỗng, comment tắt linter, lộ secret) và Tầng chỉ số định lượng có công cụ đo đi kèm (coverage, type check, lint, latency, bảo mật, leakage/metric gate).

Nguyên lý then chốt: thắt chặt tiêu chuẩn thì im lặng thông qua, nới lỏng hoặc hạ chuẩn dù chỉ một dòng đều phải bị phát hiện và chặn lại công khai.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Khởi tạo dự án hoặc tính năng lớn nhưng chưa có ngưỡng chất lượng bằng văn bản trong `CONSTRAINTS.md`.
  - Phát hiện dấu hiệu âm thầm hạ chuẩn để ép CI/test xanh (thêm `# noqa`, `# type: ignore`, `@ts-ignore`, `eslint-disable`, `@pytest.mark.skip`, xóa assertion, viết stub `NotImplemented`).
  - Cần chốt ngưỡng coverage, latency, kích thước bundle hoặc ngưỡng chống rò rỉ dữ liệu cho CI và review.
- **Điều kiện tiên quyết:**
  - Có quyền kiểm tra stack công nghệ (`requirements.txt`, `package.json`, `.github/workflows/`) và phỏng vấn người dùng nếu ở chế độ tương tác.

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Tech stack, test runner, linter hiện có của dự án | File `CONSTRAINTS.md` tại gốc dự án (Floor + Chỉ số có lệnh kiểm + Ratchets + Ngoại lệ) |
| Mục tiêu chất lượng từ người dùng (qua tối đa 4 câu hỏi) | Script kiểm tra nhanh/đầy đủ và luật bảo vệ sàn chất lượng trên diff |

## 4. Quy trình chi tiết

### Bước 1: Tự Khảo sát Stack Trước khi Hỏi
Đọc các file cấu hình sẵn có (`requirements.txt`, `pyproject.toml`, `package.json`, `pytest.ini`, `.github/workflows/`) để biết ngôn ngữ, test runner, linter và công cụ đo coverage hiện có. Tóm tắt ngắn gọn rồi mới hỏi phần còn thiếu.

### Bước 2: Chốt Yêu cầu qua Tối đa 4 Câu hỏi Có Giá trị Mặc định
Nếu người dùng chưa chốt chuẩn, hỏi lần lượt tối đa 4 chiều (mỗi câu có gợi ý mặc định hợp lý): (1) Chiều nào cần ép buộc ngoài Floor (Coverage code mới, Security scan, Performance budget, Accessibility, Architecture boundary / Anti-leakage); (2) Khi check lỗi thì chặn cứng (Block) hay cảnh báo (Warn); (3) Dùng ngưỡng mục tiêu cố định hay đo mức hiện tại làm sàn khóa tụt lùi (Ratchet); (4) Thời gian chạy check tối đa chấp nhận được ở cuối mỗi task (mặc định 90 giây tại local, check nặng đẩy lên CI).

### Bước 3: Ghi Hợp đồng vào `CONSTRAINTS.md`
Mỗi dòng trong bảng "Enforced with numbers" bắt buộc phải đi kèm tên lệnh kiểm chứng thực tế (ví dụ `pytest --cov`, `ruff check`, `mypy .`, `tsc --noEmit`, `pip-audit`). Một con số không có lệnh đo chỉ là mong muốn, không phải ràng buộc. Đảm bảo có ít nhất một công cụ kiểm định độc lập bên ngoài bộ test do agent tự viết.

### Bước 4: Thiết lập Sàn mặc định (Floor) và Bảo vệ Diff
Mọi thay đổi đều chịu kiểm soát của 5 quy tắc sàn: (1) Không thêm comment tắt cảnh báo mới (`# noqa`, `# type: ignore`, `@ts-ignore`, `eslint-disable`); (2) Không để lại stub rỗng hoặc `catch {}` nuốt lỗi; (3) Không skip hoặc xóa test, không rút assertion ra khỏi test đang giữ; (4) Không để lọt secret; (5) Không tự sửa `CONSTRAINTS.md` hạ ngưỡng trong cùng nhánh tính năng đang lỗi. Tham khảo mẫu kiểm tra diff trong `references/floor-guard.md`.

### Bước 5: Áp dụng Cơ chế Ratchet cho Codebase Cũ
Với codebase đã có sẵn ở mức thấp (ví dụ coverage 62%), không đặt ngưỡng chặn cứng 80% gây đỏ build liên tục. Ghi nhận mức hiện tại vào bảng "Measured, not yet enforced" với hướng "must not fall" và nâng sàn dần mỗi khi chỉ số cải thiện. Mọi ngoại lệ tạm thời phải ghi rõ chủ sở hữu và ngày hết hạn (tối đa 90 ngày).

## 5. Deliverables

- `CONSTRAINTS.md` đầy đủ: Floor, Enforced with numbers, Ratchets và bảng Exceptions có ngày hết hạn.
- Liên kết nhắc đọc `CONSTRAINTS.md` trong `AGENTS.md`.
- Lệnh chạy check nhanh (`< 5s` sau mỗi edit) và check đầy đủ (cuối task / trong CI).

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| `spec-driven-development`, `interview-me` | `test-driven-development`, `code-review-and-quality`, `ci-cd-and-automation` |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Đặt ngưỡng không có công cụ kiểm chứng:** Ghi "Coverage >= 80%" nhưng chưa cài `pytest-cov` hoặc chưa cấu hình lệnh chạy. Phòng tránh: mỗi dòng trong bảng phải có lệnh chạy thử thành công ngay ngày đầu.
- **Đưa check nặng vào vòng lặp edit:** Chạy mutation test hoặc scan toàn repo sau mỗi sửa đổi nhỏ khiến người dùng tắt luôn check (`--no-verify`). Phòng tránh: phân tầng fast (< 5s), task-end (< 90s), CI (đầy đủ).
- **Vừa sửa code vừa hạ ngưỡng trong `CONSTRAINTS.md`:** Lách luật để vượt gate. Phòng tránh: tách riêng mọi thay đổi `CONSTRAINTS.md` cần người dùng duyệt tường minh.

## 8. Definition of Done

- [ ] `CONSTRAINTS.md` tồn tại tại gốc dự án với lý do rõ ràng cho từng con số.
- [ ] Floor mặc định đang pass sạch trên codebase hiện tại.
- [ ] Mọi chiều được chọn đều có công cụ và lệnh chạy kiểm chứng được ngay.
- [ ] Có ít nhất một kiểm định độc lập ngoài bộ unit test tự viết.
- [ ] `AGENTS.md` có chỉ dẫn bắt buộc đọc `CONSTRAINTS.md`.

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"Đợi code ổn định rồi mới viết ràng buộc chất lượng"* -> **Bác bỏ:** Code sẽ luôn tự định hình theo những gì được phép trong lúc phát triển; không khóa sàn sớm sẽ tích tụ nợ kỹ thuật.
- [X] *"Có bộ unit test là đủ ràng buộc rồi"* -> **Bác bỏ:** Unit test do cùng agent viết không đo được coverage code mới, lỗ hổng dependency hay độ phức tạp kiến trúc.
- [X] *"Tạm thêm `# type: ignore` hoặc `@pytest.mark.skip` để qua bước này đã"* -> **Bác bỏ:** Tắt đèn báo lỗi là cách nhanh nhất làm hỏng hợp đồng chất lượng; phải sửa nguyên nhân gốc hoặc đăng ký ngoại lệ có hạn định.
