# SKILL_TEMPLATE.md — Khung Chuẩn 9 Mục để Soạn `SKILL.md`

File này là khuôn mẫu bắt buộc. Mọi `SKILL.md` trong `.agents/skills/` phải tuân theo đúng cấu trúc 9 mục dưới đây để agent định tuyến và thực thi nhất quán.

---

## Quy ước Bắt buộc

- Ngôn ngữ: Tiếng Việt. Giữ nguyên thuật ngữ kỹ thuật Tiếng Anh (DataLoader, loss, checkpoint, leakage, baseline, metric, endpoint, schema...).
- Không emoji, không icon, không ký tự vẽ khung hộp.
- Không chèn khối code dài vào `SKILL.md`. Mô tả bằng văn xuôi và bảng.
- Frontmatter YAML gồm đúng 2 khóa: `name` (trùng khớp tuyệt đối với tên thư mục chứa file) và `description` (một câu Tiếng Việt mô tả mục đích và điều kiện kích hoạt).

---

## Cấu trúc 9 Mục Chuẩn

### Phần frontmatter
Hai khóa `name` và `description` nằm giữa hai dòng phân cách YAML.

### 1. Tổng quan
Từ 2 đến 3 đoạn văn nêu rõ: vấn đề skill giải quyết, triết lý cốt lõi và vai trò trong vòng đời dự án (hỗ trợ cả SWE và DS/AI nếu là skill dùng chung). Kết thúc bằng một câu nêu nguyên lý then chốt.

### 2. Khi nào kích hoạt (Triggers)
- **Dấu hiệu kích hoạt:** Liệt kê các tình huống, cụm từ, triệu chứng hoặc trạng thái dự án kích hoạt skill.
- **Điều kiện tiên quyết:** Liệt kê những gì phải có sẵn trước khi skill chạy.

### 3. Hợp đồng Input / Output
Bảng hai cột `Input (nhận vào)` và `Output (trả ra)`.

### 4. Quy trình chi tiết
Các bước tuần tự (`Bước 1`, `Bước 2`...). Mỗi bước nêu rõ hành động, lý do kỹ thuật và kết quả kỳ vọng. Nếu skill áp dụng cho cả SWE và DS/AI, tách nhánh rõ bên trong bước thực thi.

### 5. Deliverables
Liệt kê tường minh các artifact phải sinh ra kèm đường dẫn lưu chuẩn.

### 6. Bàn giao (Handoff)
Bảng hai cột `Skill trước (upstream)` và `Skill sau (downstream)`.

### 7. Chế độ thất bại thường gặp (Failure Modes)
Các lỗi đặc thù kèm dấu hiệu nhận biết và cách phòng tránh.

### 8. Definition of Done
Danh sách tiêu chí đo lường được dạng tick-box.

### 9. Chống biện minh (Anti-Rationalization)
Danh sách các câu ngụy biện thường gặp đi kèm lý do bác bỏ, định dạng: `- [X] *"Ngụy biện"* -> **Bác bỏ:** Lý do`.
