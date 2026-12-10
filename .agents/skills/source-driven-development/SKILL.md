---
name: source-driven-development
description: Neo mọi quyết định triển khai kỹ thuật phần mềm và AI vào tài liệu chính thức của đúng phiên bản thư viện đang cài đặt, loại bỏ cú pháp deprecated và tham số bị suy đoán.
---

# source-driven-development

## 1. Tổng quan

Các framework phần mềm hiện đại và thư viện học sâu (PyTorch 2.x, Hugging Face Transformers, Scikit-learn, FastAPI, Streamlit, Pydantic v2, React/Next.js) thay đổi API rất nhanh giữa các phiên bản. Rủi ro thường gặp của AI Agent là dựa vào ký ức cũ để tạo ra keyword argument không tồn tại hoặc dùng pattern đã bị deprecated.

Skill này bắt buộc mọi quyết định sử dụng API không tầm thường phải được kiểm chứng trực tiếp qua tài liệu chính thức hoặc kiểm tra chữ ký hàm thực tế trong môi trường đang chạy trước khi đưa vào mã nguồn.

Nguyên lý then chốt: không bao giờ đoán chữ ký hàm hay hành vi thư viện — phải kiểm chứng trực tiếp theo đúng phiên bản đang cài đặt.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Triển khai tính năng sử dụng các API nâng cao (ví dụ `torch.amp`, DataLoader, Transformers Trainer, Optuna pruner, Pydantic v2 validators, Streamlit session/charts, DB ORM migrations).
  - Gặp lỗi `TypeError` về tham số không mong đợi hoặc cảnh báo `DeprecationWarning`.
  - Nâng cấp phiên bản thư viện mới trong `requirements.txt` hoặc `package.json`.
- **Điều kiện tiên quyết:**
  - Biết rõ thư viện và phiên bản thực tế đang dùng trong môi trường.

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Tên thư viện, phiên bản và bài toán cần giải quyết | Cú pháp API hợp lệ đã xác thực theo tài liệu chính thức |
| Cảnh báo deprecated hoặc lỗi `TypeError` | Mã nguồn cập nhật chuẩn mới kèm nguồn tham chiếu trong comment/docstring |

## 4. Quy trình chi tiết

### Bước 1: Xác định Phiên bản Thư viện Thực tế
Kiểm tra phiên bản chính xác đang cài trong môi trường thực thi (qua `requirements.txt`, `environment_snapshot.json`, `package-lock.json` hoặc lệnh kiểm tra metadata Python). Không tra cứu mù mà không biết version đích.

### Bước 2: Tra cứu Tài liệu Chính thức của Đúng Phiên bản
Ưu tiên tài liệu chính thức của dự án nguồn (PyTorch docs, Hugging Face docs, FastAPI docs, Streamlit docs, MDN, official release notes) thay vì bài blog cũ hoặc snippet không rõ năm. Kiểm tra lưu ý breaking change giữa các phiên bản lớn (ví dụ Pydantic v1 sang v2, Torchvision `transforms` sang `transforms.v2`, `torch.cuda.amp.autocast()` sang `torch.amp.autocast('cuda')`).

### Bước 3: Kiểm chứng Chữ ký Hàm Trực tiếp (Runtime Signature Check)
Nếu không chắc chắn tuyệt đối về tên tham số, giá trị mặc định hoặc kiểu trả về của một hàm trong môi trường hiện tại, dùng lệnh kiểm tra chữ ký thực tế (`inspect.signature` trong Python hoặc type definition `.d.ts` trong TypeScript) trước khi viết vào `src/`.

### Bước 4: Thay thế Pattern Deprecated
Loại bỏ các API có cảnh báo deprecated (`optimizer.zero_grad(set_to_none=True)`, chuẩn mới của `statsmodels`, `yfinance` `auto_adjust=False` tường minh...) và ghi chú ngắn lý do/nguồn tham khảo cho các cấu hình không hiển nhiên ngay trong docstring hoặc `src/*/README.md`.

### Bước 5: Chạy Thử Mẫu Nhỏ trước khi Tích hợp
Xác nhận API mới hoạt động đúng với một đầu vào tối giản (smoke call) trước khi đưa vào pipeline chính hoặc vòng lặp huấn luyện lớn.

## 5. Deliverables

- Danh sách API trọng yếu đã xác thực đúng phiên bản môi trường.
- Mã nguồn sạch không còn deprecation warning hay tham số suy đoán.
- Tài liệu dẫn nguồn cho các tham số thuật toán hoặc cấu hình đặc biệt.

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| `planning-and-task-breakdown` | `incremental-implementation`, `test-driven-development`, `environment-and-reproducibility` |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Suy đoán keyword argument (Hallucinated Arguments):** Viết tham số nghe hợp lý nhưng không tồn tại ở bản đang cài. Phòng tránh: kiểm tra chữ ký hàm trực tiếp ở Bước 3.
- **Trộn cú pháp giữa 2 phiên bản lớn:** Dùng API v1 trên thư viện v2 gây lỗi ngầm hoặc warning hàng loạt. Phòng tránh: xác định phiên bản ở Bước 1 trước khi viết code.
- **Tin vào ví dụ cũ trên diễn đàn:** Sao chép snippet lỗi thời hoặc chứa lỗ hổng. Phòng tránh: neo theo tài liệu chính thức ở Bước 2.

## 8. Definition of Done

- [ ] Đã xác nhận phiên bản thực tế của các thư viện trọng yếu.
- [ ] Mọi API mới hoặc phức tạp đã được kiểm tra chữ ký hoặc đối chiếu tài liệu chính thức.
- [ ] Không phát sinh `DeprecationWarning` mới từ code tự viết khi chạy test.
- [ ] Đã chạy kiểm chứng thực tế hành vi API trên mẫu nhỏ trước khi ghép pipeline.

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"Tôi nhớ rõ hàm này từng nhận tham số này trước đây"* -> **Bác bỏ:** Chữ ký hàm thay đổi giữa các bản minor/major; kiểm chứng mất vài giây và loại bỏ hoàn toàn lỗi runtime.
- [X] *"Cảnh báo deprecated vẫn chạy được nên giữ nguyên cho nhanh"* -> **Bác bỏ:** Cú pháp deprecated dễ bị xóa ở bản cập nhật kế tiếp trên Kaggle hoặc CI, làm gãy khả năng tái lập.
- [X] *"Đoán tên tham số, nếu lỗi pytest báo sau"* -> **Bác bỏ:** Một số API nhận `**kwargs` nên không báo lỗi ngay mà âm thầm bỏ qua tham số sai.
