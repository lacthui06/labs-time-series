---
name: kaggle-remote-execution
description: Quản lý quy trình thực thi huấn luyện trên Kaggle GPU hoặc môi trường từ xa an toàn, xử lý đường dẫn input/working, DataLoader shm, Kaggle Secret, bẫy Clean Slate và thu hồi notebook có output.
---

# kaggle-remote-execution

## 1. Tổng quan

Khi workload vượt quá tài nguyên CPU/GPU cục bộ, Kaggle GPU (hoặc máy chủ GPU từ xa) là giải pháp hiệu quả, nhưng môi trường container từ xa có nhiều cạm bẫy đặc thù khiến hàng giờ quota bị lãng phí nếu thiếu chuẩn bị: thư mục `/kaggle/input/` chỉ đọc, phân vùng `/dev/shm` nhỏ gây chết `DataLoader`, phiên trắng tinh không có sẵn thư mục `data/`, lỗi `NameError` ở cell cuối làm mất sạch file nén, và đặc biệt là hiểu lầm về vị trí lưu file `.ipynb` tương tác.

Skill này chuẩn hóa toàn bộ vòng đời đẩy job lên Kaggle và thu hồi artifact về máy cục bộ: chỉ lên Kaggle sau khi vượt qua checklist `pre_remote_gpu.md`, bảo vệ secret tuyệt đối và thu hồi đủ cả artifact lẫn notebook đã chạy có output.

Nguyên lý then chốt: không bao giờ dùng GPU từ xa để sửa lỗi code cơ bản; mọi dữ liệu ghi ra đĩa phải nằm dưới `/kaggle/working/` và file `.ipynb` tương tác phải thu hồi qua giao diện web của Kaggle.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Người dùng thống nhất chuyển bước huấn luyện nặng từ local sang Kaggle GPU.
  - Cần đóng gói script/notebook chạy Kaggle (`export_kaggle_kernel.py`), xử lý secret đẩy Git hoặc gỡ lỗi runtime trên Kaggle.
  - Cần thu hồi gói artifacts và file `.ipynb` đầy đủ output sau khi chạy xong phiên Kaggle.
- **Điều kiện tiên quyết:**
  - Đã pass toàn bộ `pytest` và 1-batch sanity overfit cục bộ theo `.agents/checklists/pre_remote_gpu.md`.

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Pipeline đã pass kiểm thử và sanity overfit tại local | Phiên chạy Kaggle hoàn chỉnh ghi vào `/kaggle/working/outputs/runs/<run_id>/` |
| Cấu hình đường dẫn động và Kaggle Secrets | Gói artifact thu hồi về `outputs/runs/` cục bộ (kèm `environment_snapshot.json`) |
| Notebook thực nghiệm sau khi chạy xong | File `.ipynb` có đầy đủ output được tải xuống và đưa vào `notebooks/` |

## 4. Quy trình chi tiết

### Bước 1: Kiểm tra Cổng `pre_remote_gpu.md` Trước khi Lên Cloud
Chạy toàn bộ `pytest`, test 1-batch overfit, commit và push code mới nhất lên Git trước khi mở Kaggle để đảm bảo phiên từ xa kéo đúng phiên bản sạch nhất.

### Bước 2: Thích ứng Đường dẫn Đọc/Ghi & Chống Bẫy Môi trường Trắng (Clean Slate)
Tự động nhận diện môi trường qua biến đường dẫn: `/kaggle/input/` luôn là chỉ đọc; toàn bộ checkpoint, ảnh, log và file trung gian phải ghi về `/kaggle/working/`. Hàm nạp dữ liệu thô bắt buộc phải hỗ trợ tự tải hoặc tự tìm đúng dataset mount trên `/kaggle/input/` nếu thư mục `data/` chưa tồn tại, tránh lỗi `FileNotFoundError` ngay cell đầu trên container trắng.

### Bước 3: Cấu hình Tài nguyên DataLoader & Secret An toàn
Đặt `num_workers` của DataLoader ở mức 0 hoặc 2 để tránh tràn `/dev/shm` gây lỗi Bus Error chết tiến trình giữa chừng; bật `pin_memory=True` khi chạy GPU. Bật Internet trong cấu hình Kaggle Notebook nếu cần tải pretrained weights hoặc dataset công khai. Đọc token qua `UserSecretsClient` (Kaggle Secrets), tuyệt đối không hard-code và không in giá trị token ra output cell.

### Bước 4: Bảo vệ Output Trực quan & Cell Cuối Cùng
Mọi hàm vẽ biểu đồ trong `src/` phải trả về đối tượng `fig` để notebook vừa lưu PNG vào `/kaggle/working/` vừa gọi `plt.show()` hiển thị trực tiếp (không lạm dụng `plt.close()` trong hàm vẽ khiến notebook trắng trơn). Kiểm tra kỹ toàn bộ biến và đường dẫn ở cell cuối cùng (nén artifact, xuất summary) để tránh `NameError` làm sập toàn bộ phiên Commit / Save & Run All ở phút chót.

### Bước 5: Thu hồi Đúng Cách Artifact & File `.ipynb` Có Output
Ghi đầy đủ cấu hình, `environment_snapshot.json`, checkpoint và biểu đồ vào `/kaggle/working/outputs/runs/<run_id>/` rồi tải về lưu nguyên vẹn ở `outputs/runs/` trên máy local. Lưu ý đặc biệt: file `.ipynb` tương tác nằm ở trạng thái trình duyệt Kaggle chứ không nằm trên đĩa container để script tự đẩy lên Git; phải tải xuống qua `File -> Download Notebook` hoặc trích từ phiên `Save Version` rồi chép vào `notebooks/`. Chỉ chạy `scripts/publish_artifacts.py` chọn lọc evidence sạch sang `outputs/published/` trước khi commit.

## 5. Deliverables

- Gói kết quả chạy Kaggle đầy đủ lưu tại `outputs/runs/<run_id>/` trên local (giữ ngoài Git).
- File `.ipynb` đã chạy có đầy đủ bảng và biểu đồ inline trong `notebooks/`.
- Evidence sạch được xuất có chọn lọc sang `outputs/published/` kèm cập nhật `walkthrough.md`.

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| `test-driven-development`, `environment-and-reproducibility`, `performance-optimization` | `walkthrough-and-experiment-tracking`, `version-control-and-artifacts`, `debugging-and-error-recovery` |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Chạm tường `/kaggle/input/` chỉ đọc:** Cố lưu checkpoint hoặc cache vào thư mục input gây lỗi permission. Phòng tránh: chuyển toàn bộ đường dẫn ghi về `/kaggle/working/` ở Bước 2.
- **Bus Error do `num_workers >= 4`:** Tràn bộ nhớ chia sẻ container sau vài batch. Phòng tránh: giữ `num_workers <= 2` ở Bước 3.
- **Sập ở cell đóng gói cuối cùng (`NameError`):** Train xong 1 giờ nhưng chết ở lệnh zip cuối làm mất sạch kết quả phiên commit ngầm. Phòng tránh: kiểm tra biến cell cuối ở Bước 4.
- **Quên thu hồi `.ipynb` có output:** Chỉ có ảnh trong `outputs/` mà file notebook trên Git vẫn trống kết quả. Phòng tránh: tải trực tiếp từ giao diện Kaggle ở Bước 5.

## 8. Definition of Done

- [ ] Đã vượt qua toàn bộ mục trong `.agents/checklists/pre_remote_gpu.md` trước khi chạy.
- [ ] Đường dẫn ghi hướng về `/kaggle/working/`, `num_workers` an toàn và secret không lộ trong output.
- [ ] Artifact gốc kèm `environment_snapshot.json` đã thu hồi về `outputs/runs/` local.
- [ ] Notebook đầy đủ output đã được tải về, đặt vào `notebooks/` và đồng bộ số liệu vào `walkthrough.md`.

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"Code trên máy chắc chạy được rồi, đẩy thẳng lên Kaggle vừa chạy vừa sửa"* -> **Bác bỏ:** Gỡ lỗi trên GPU từ xa tốn thời gian khởi động container và đốt hạn mức GPU tuần; luôn pass test local trước.
- [X] *"Script trong Kaggle sẽ tự commit luôn cả file notebook lên Git"* -> **Bác bỏ:** Container không có quyền ghi file notebook đang mở trên web UI của Kaggle; phải tải thủ công qua Save Version / Download.
- [X] *"Không có GPU thì không được phép chạy full training ở local"* -> **Bác bỏ:** Việc chọn local CPU/GPU hay Kaggle phụ thuộc vào kích thước bài toán và ngân sách đã thống nhất, không ép chạy remote vô điều kiện.
