---
name: debugging-and-error-recovery
description: Hướng dẫn gỡ lỗi có hệ thống từ nguyên nhân gốc cho cả ứng dụng phần mềm (build, test fail, API/UI bug) lẫn vòng lặp Deep Learning (CUDA OOM, loss NaN/Inf, gradient tiêu biến, lỗi Kaggle).
---

# debugging-and-error-recovery

## 1. Tổng quan

Khi lỗi xảy ra, phản xạ thử sửa mò từng tham số hoặc vá tạm triệu chứng bên ngoài chỉ che giấu vấn đề và khiến lỗi tái phát ở nơi khác nghiêm trọng hơn. Trong hệ thống phần mềm, vá triệu chứng tạo ra chuỗi bug dây chuyền; trong Deep Learning, giảm bừa learning rate khi gặp NaN thường che giấu lỗi chia cho 0 hoặc dữ liệu đầu vào hỏng.

Skill này áp đặt quy trình chẩn đoán có kỷ luật: Tái hiện tối giản -> Khoanh vùng ranh giới -> Cô lập bằng assertion/telemetry -> Sửa tận gốc cấu trúc -> Khóa hàng rào test phòng tái diễn, bao phủ đầy đủ từ bug SWE thông thường đến lỗi đặc thù GPU và Kaggle.

Nguyên lý then chốt: luôn tìm và xử lý nguyên nhân gốc (Root Cause) ở đúng tầng phát sinh, tuyệt đối không dùng cách vá tạm để dập thông báo lỗi.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Bộ test thất bại, build hỏng hoặc tính năng từng chạy tốt đột nhiên lỗi.
  - Gặp `RuntimeError: CUDA out of memory`, loss thành `NaN` hoặc `Inf`, gradient bùng nổ/tiêu biến khiến loss không giảm.
  - DataLoader bị kill đột ngột (`Bus error` trên Kaggle), `Permission denied` khi ghi file, hoặc `Connection refused`.
  - Lỗi API/Database/Frontend không rõ nguyên nhân từ log hiện tại.
- **Điều kiện tiên quyết:**
  - Có thông báo lỗi, stack trace hoặc hành vi sai lệch quan sát được.

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Thông báo lỗi, stack trace hoặc biểu hiện sai | Chẩn đoán chính xác nguyên nhân gốc và vị trí ranh giới phát sinh |
| Pipeline hoặc mã nguồn đang bị lỗi | Bản sửa lỗi cấu trúc sạch, không vá tạm |
| | Regression test mới khóa chặt lỗi không quay lại + ghi chú vào `internal_changes.md` |

## 4. Quy trình chi tiết

### Bước 1: Tái hiện Lỗi ở Trạng thái Tối giản
Thu nhỏ phạm vi tái hiện xuống mức nhanh nhất: một test case đơn lẻ cho SWE hoặc một mini-batch nhỏ với seed cố định cho DL. Không gỡ lỗi trực tiếp bằng cách chạy lại toàn bộ hệ thống mất nhiều phút mỗi lần thử.

### Bước 2: Khoanh vùng Ranh giới Bằng Quan sát Thực tế
Chia luồng thực thi thành các ranh giới rõ ràng: với SWE là Input validation -> Service logic -> DB/External API -> Response/UI; với DL là Dataset/DataLoader -> Model Forward -> Loss Calculation -> Backward/Optimizer Step. Kiểm tra dữ liệu thực tế tại từng ranh giới bằng assertion (`assert not torch.isnan(x).any()`, in shape tensor, log có cấu trúc hoặc DevTools Network/Console) để tìm điểm đầu tiên giá trị bị lệch.

### Bước 3: Xử lý Nhóm Lỗi Cạn bộ nhớ & Runtime GPU / Kaggle
Với `CUDA out of memory`: giảm `batch_size` kết hợp Gradient Accumulation để giữ nguyên batch size hiệu dụng, bật Automatic Mixed Precision (`torch.amp.autocast`), đảm bảo tích lũy loss bằng `.item()` thay vì giữ nguyên computation graph tensor, và giải phóng cache bộ nhớ đúng lúc. Với lỗi Kaggle: đặt `num_workers` bằng 0 hoặc 2 để không cạn `/dev/shm`, trỏ toàn bộ thao tác ghi về `/kaggle/working/` (tránh `/kaggle/input/` chỉ đọc), và kiểm tra cấu hình Internet/auto-download cho container mới.

### Bước 4: Xử lý Nhóm Lỗi Bất ổn Số học (Loss NaN / Inf / Không Hội tụ)
Kiểm tra dữ liệu đầu vào trước tiên (tìm NaN, Inf, chia cho 0 trong chuẩn hóa, `log(0)` thiếu epsilon), xác nhận nhãn hợp lệ với hàm loss (`CrossEntropyLoss` cần `int64` trong `[0, C-1]`), thêm gradient clipping (`clip_grad_norm_`), kiểm tra learning rate và ổn định số học của scheduler.

### Bước 5: Sửa Cấu trúc & Kiểm tra Tác dụng Phụ
Triển khai bản sửa giải quyết tận gốc vấn đề theo thiết kế trong `DESIGN.md`. Sau khi sửa, chạy lại toàn bộ test liên quan (không chỉ chạy lại đúng 1 case vừa lỗi) để bảo đảm không gây hồi quy sang phần khác.

### Bước 6: Khóa Hàng rào Phòng Tái diễn & Ghi Nhật ký Kỹ thuật
Viết ngay một test tự động tái hiện đúng lỗi vừa sửa (regression test) vào `tests/`. Ghi ngắn gọn nguyên nhân gốc và cách khắc phục vào `internal_changes.md` (local-only, không đẩy nhật ký sửa lỗi vào báo cáo khoa học `walkthrough.md`).

## 5. Deliverables

- Xác định rõ nguyên nhân gốc và bằng chứng tái hiện trước/sau sửa.
- Bản sửa cấu trúc sạch trong `src/`.
- Regression test mới pass trong `tests/`.
- Ghi nhận sự cố kỹ thuật vào `internal_changes.md`.

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| `test-driven-development`, `doubt-driven-development`, `kaggle-remote-execution` | `test-driven-development` (regression test), `performance-optimization`, `code-review-and-quality` |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Đoán và sửa nhiều chỗ cùng lúc:** Đổi 4-5 thứ một lúc rồi không biết cái nào sửa được lỗi, thậm chí tạo thêm lỗi mới. Phòng tránh: khoanh vùng từng ranh giới ở Bước 2 và sửa từng bước.
- **Vá triệu chứng (Band-aid Fix):** Bọc `try/except pass`, giảm đại learning rate hoặc bỏ qua mẫu lỗi thay vì sửa nguồn gây NaN/null. Phòng tránh: xử lý nguyên nhân gốc ở Bước 4-5.
- **Tích lũy đồ thị PyTorch gây tràn RAM/VRAM:** Cộng dồn tensor `total_loss += loss` thay vì `loss.item()`. Phòng tránh: kiểm tra kiểu dữ liệu tích lũy ở Bước 3.

## 8. Definition of Done

- [ ] Đã tái hiện lỗi ở mức tối giản và xác định đúng nguyên nhân gốc.
- [ ] Bản sửa giải quyết đúng cấu trúc, không nuốt lỗi hay che giấu triệu chứng.
- [ ] Đã thêm test tự động ngăn lỗi cũ quay lại.
- [ ] Toàn bộ test suite liên quan pass sau chỉnh sửa cuối cùng.

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"Giảm learning rate xuống 10 lần là hết NaN ngay, khỏi tìm nguyên nhân"* -> **Bác bỏ:** Dữ liệu chứa 0 hoặc NaN vẫn sẽ làm sập các run sau; phải tìm điểm phát sinh NaN đầu tiên.
- [X] *"Lỗi sửa xong rồi, chạy lại thấy được là ổn, không cần viết thêm test"* -> **Bác bỏ:** Lỗi từng xảy ra rất dễ tái phát khi refactor sau này nếu thiếu test khóa chặt.
- [X] *"Bọc try/except để hệ thống đừng crash là được"* -> **Bác bỏ:** Nuốt ngoại lệ âm thầm làm sai lệch kết quả và biến lỗi dễ sửa thành thảm họa âm thầm.
