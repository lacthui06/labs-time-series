---
name: test-driven-development
description: Áp dụng chu trình Red-Green-Refactor cho cả kỹ thuật phần mềm (unit, integration, contract test) lẫn Data Science / Deep Learning (toàn vẹn dữ liệu, chống rò rỉ, chiều tensor và 1-batch sanity overfit).
---

# test-driven-development

## 1. Tổng quan

Kiểm thử tự động là lá chắn quan trọng nhất bảo vệ hành vi hệ thống trước hồi quy và các lỗi câm (silent bugs). Trong phát triển phần mềm truyền thống, lỗi thường làm hỏng build hoặc văng exception; nhưng trong Machine Learning và Deep Learning, một pipeline có thể chạy trơn tru từ đầu đến cuối mà vẫn sai hoàn toàn về toán học hoặc bị rò rỉ dữ liệu từ tương lai.

Skill này thống nhất quy trình TDD theo hai nhánh dùng chung một kỷ luật Red-Green-Refactor: viết bài test thất bại đúng hành vi mong muốn trước, cài đặt mã nguồn tối giản để test xanh, rồi refactor sạch sẽ trong khi giữ test luôn xanh.

Nguyên lý then chốt: test chỉ chứng minh được điều nó thực sự kiểm tra bằng assertion; không được tin vào code chưa qua kiểm thử thực tế, và tuyệt đối không huấn luyện mô hình lớn khi chưa qua chốt chặn 1-batch sanity overfit cục bộ.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Triển khai hàm nghiệp vụ, endpoint API, thành phần UI hoặc sửa bất kỳ lỗi logic nào (viết regression test tái hiện lỗi trước khi sửa).
  - Triển khai `Dataset`, `DataLoader`, tiền xử lý, chia tập, tính metric hoặc kiến trúc `nn.Module` mới.
  - Trước khi chạy full training hoặc đẩy job lên Kaggle/Cloud GPU.
- **Điều kiện tiên quyết:**
  - Đã có hợp đồng I/O (API schema hoặc Data/Tensor contract) và đọc `CONSTRAINTS.md`.

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Đặc tả hành vi hoặc Data/Tensor contract | Bộ test tự động trong `tests/` (unit, contract, anti-leakage, sanity overfit) |
| Lỗi đã được phát hiện | Test tái hiện lỗi trước khi sửa (regression test) |
| Mã nguồn triển khai | Kết quả chạy thực tế `pytest` / test runner pass 100% không skip hoặc giả lập gian lận |

## 4. Quy trình chi tiết

### Bước 1: Khám phá Stack & Thiết lập Chu trình Red-Green-Refactor
Kiểm tra test runner sẵn có của dự án (`pytest`, `vitest`, `jest`, `go test`). Luôn đi theo 3 pha: Red (viết test mô tả đúng hợp đồng đầu vào/đầu ra và biên lỗi, chạy để xác nhận test thất bại đúng lý do thiếu cài đặt); Green (viết code tối giản đủ để test xanh); Refactor (tối ưu cấu trúc trong khi chạy lại test bảo đảm không hồi quy). Không viết test chỉ chạy qua code mà thiếu assertion cụ thể.

### Bước 2: Bộ Kiểm thử Bắt buộc cho Nhánh Phần mềm (SWE / API / UI)
Kiểm tra hành vi công khai thay vì chi tiết nội bộ dễ đổi: đầu vào hợp lệ, trường hợp biên (rỗng, null, giá trị cực đại, biên múi giờ), mã lỗi HTTP/Exception khi đầu vào sai định dạng (400/422), quyền truy cập (authorization) và tính bất biến của dữ liệu sau thao tác. Tránh lạm dụng mock quá mức làm test chỉ kiểm tra bản thân mock mà không kiểm tra logic thật.

### Bước 3: Bộ Kiểm thử Toàn vẹn Dữ liệu & Chống Rò rỉ (DS/AI Gate 1)
Kiểm tra schema bắt buộc, kiểu dữ liệu, phát hiện NaN/Inf và kiểm tra ranh giới chia tập: tập Train/Val/Test không được trùng lặp mẫu hay ID định danh; với chuỗi thời gian, thứ tự thời gian phải đơn điệu tăng, không có target nào ở cửa sổ Train vượt sang biên Val/Test; scaler/imputer/encoder phải báo `LeakageError` nếu có dấu hiệu fit trên dữ liệu ngoài Train.

### Bước 4: Bộ Kiểm thử Lazy-Loading & Tensor Shape Contract (DS/AI Gate 2)
Xác nhận `Dataset.__init__` không nạp toàn bộ dữ liệu nặng vào RAM, trả về đúng tensor `dtype` (`float32` cho đặc trưng, `int64` cho nhãn lớp hoặc `float32` cho hồi quy). Truyền một batch tổng hợp nhỏ qua mô hình để khẳng định shape đầu ra khớp đúng hợp đồng `(Batch, Horizon)` hoặc `(Batch, NumClasses)`, không có giá trị NaN/Inf và gradient lan truyền được về mọi tham số cần học.

### Bước 5: Bài Test 1-Batch Sanity Overfit (DS/AI Gate 3 — Sống còn)
Cô lập một mini-batch nhỏ cố định (4 đến 8 mẫu) với seed cố định và chạy vòng lặp tối ưu ngắn (khoảng 30-50 bước). Yêu cầu loss giảm mạnh tiệm cận 0 (và accuracy đạt 100% đối với phân loại). Nếu mô hình không học vẹt nổi 8 mẫu này, kiến trúc, hàm loss, tỷ lệ learning rate hoặc nhãn đang có lỗi nghiêm trọng — phải dừng và sửa ngay trước khi tốn tài nguyên chạy full training.

### Bước 6: Kiểm thử Đường dẫn Môi trường & Save/Load Parity
Kiểm tra thích ứng đường dẫn (local vs `/kaggle/working/`), kiểm tra lưu và nạp lại checkpoint cho kết quả dự đoán khớp trong sai số dấu phẩy động cho phép, và xác nhận `pytest` chạy nhanh nhờ dùng dữ liệu fixture nhỏ thay vì đọc dataset lớn.

## 5. Deliverables

- Bộ test sạch theo từng phân hệ trong `tests/` (`test_config.py`, `test_data_and_leakage.py`, `test_models_and_shapes.py`, `test_training_sanity.py`, `test_api_or_inference.py`).
- Bằng chứng thực tế `pytest` pass 100% sau thay đổi cuối cùng.
- Bằng chứng pass 1-batch sanity overfit cho các mô hình học sâu.

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| `spec-driven-development`, `planning-and-task-breakdown`, `incremental-implementation` | `code-review-and-quality`, `kaggle-remote-execution`, `debugging-and-error-recovery`, `walkthrough-and-experiment-tracking` |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Test hình thức thiếu assertion (Assertion-free Test):** Chạy hàm không lỗi là coi như pass nhưng không kiểm tra giá trị trả về. Phòng tránh: mọi test phải kiểm tra giá trị, shape hoặc ngoại lệ cụ thể.
- **Mock quá đà làm lệch thực tế:** Test xanh trên dữ liệu mock nhưng lỗi ngay khi chạy thật. Phòng tránh: giữ test tích hợp trên dữ liệu thật thu nhỏ hoặc boundary thật.
- **Bỏ qua 1-batch sanity overfit:** Đốt hàng giờ GPU cho mô hình bị đứt đồ thị gradient hoặc sai nhãn. Phòng tránh: khóa cứng thành bài test bắt buộc ở Bước 5.
- **Xóa hoặc skip test để ép build xanh:** Vi phạm sàn chất lượng `CONSTRAINTS.md`. Phòng tránh: luôn sửa code hoặc sửa kỳ vọng hợp lệ sau khi đối chiếu spec.

## 8. Definition of Done

- [ ] Mọi tính năng mới, bản vá lỗi hoặc module ML/DL đều có test đi kèm viết đúng chuẩn.
- [ ] Có test kiểm tra biên, lỗi đầu vào, chống rò rỉ dữ liệu và tensor shape contract.
- [ ] Mô hình học sâu đã pass bài test 1-batch sanity overfit cục bộ.
- [ ] Toàn bộ bộ test chạy qua và pass 100% không bị skip vô cớ sau lần sửa cuối cùng.

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"Code đơn giản quá, nhìn bằng mắt là biết đúng rồi"* -> **Bác bỏ:** Lỗi off-by-one, sai trục tensor và hồi quy về sau thường xuất hiện ở chính những hàm tưởng chừng đơn giản nhất.
- [X] *"Test chạy trên Kaggle luôn cho tiện, local không cần test overfit"* -> **Bác bỏ:** Chạy trực tiếp trên GPU từ xa khi chưa qua kiểm tra 5 giây cục bộ gây lãng phí quota và khó gỡ lỗi.
- [X] *"Test này tự nhiên fail do môi trường, skip tạm để commit"* -> **Bác bỏ:** Skip test che giấu sự cố và vi phạm `CONSTRAINTS.md`; phải tìm nguyên nhân gốc hoặc sửa test cho đúng hợp đồng.
