---
name: environment-and-reproducibility
description: Quản lý tính tái lập kết quả tuyệt đối trong lập trình và AI/DL qua cố định seed tại một điểm vào duy nhất, chế độ deterministic, suy ra Requires-Python thật và ghi environment_snapshot.json cho từng run.
---

# environment-and-reproducibility

## 1. Tổng quan

Một kết quả thực nghiệm không tái lập được thì không có giá trị khoa học, không thể so sánh công bằng giữa mô hình baseline với mô hình cải tiến và không thể gỡ lỗi ổn định khi chuyển giữa máy local với môi trường từ xa (Kaggle GPU hoặc CI).

Tính ngẫu nhiên trong Deep Learning len lỏi ở nhiều tầng: khởi tạo trọng số, thứ tự shuffle của DataLoader và worker phụ, dropout, augmentation, và các thuật toán song song không xác định trên GPU CUDA. Song song đó, khác biệt âm thầm giữa phiên bản Python, PyTorch hay Scikit-learn giữa các máy cũng có thể làm lệch kết quả hoặc phá vỡ API.

Nguyên lý then chốt: mọi nguồn ngẫu nhiên phải được cố định tại một điểm vào duy nhất và mọi thông số môi trường thực thi phải được chụp lại ở mỗi lần chạy trước khi kết quả được công nhận.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Khởi tạo dự án mới hoặc thiết lập `src/utils/seed.py` và `src/utils/provenance.py`.
  - Hai lần chạy cùng cấu hình và dữ liệu nhưng ra loss/metric khác nhau.
  - Đồng bộ môi trường giữa máy local (Windows/Linux/macOS) với Kaggle GPU hoặc CI runner.
  - Chuẩn bị xuất bản `requirements.txt` hoặc `outputs/published/` cho nghiệm thu.
- **Điều kiện tiên quyết:**
  - Có danh sách thư viện sử dụng và điểm vào thực thi của pipeline.

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Danh sách phụ thuộc trong `requirements.txt` và cấu hình seed | Hàm `set_global_seed()` tập trung tại `src/utils/seed.py` |
| Môi trường runtime thực tế (local hoặc Kaggle/CI) | `requirements.txt` ghi đủ `Requires-Python` suy ra + bản Python đã kiểm chứng |
| | File `outputs/runs/<run_id>/environment_snapshot.json` bất biến cho mỗi run |

## 4. Quy trình chi tiết

### Bước 1: Kiểm kê Toàn bộ Nguồn Ngẫu nhiên
Liệt kê mọi vị trí phát sinh ngẫu nhiên trong pipeline: `PYTHONHASHSEED`, thư viện chuẩn `random`, `numpy.random`, `torch.manual_seed`, `torch.cuda.manual_seed_all`, generator của `DataLoader` (`worker_init_fn`), thuật toán tách tập / cross-validation / Optuna `TPESampler(seed=...)`, và phép biến đổi augmentation.

### Bước 2: Cố định Seed tại Một Điểm vào Duy nhất
Cài đặt hàm `set_global_seed(seed=42, deterministic=True)` trong `src/utils/seed.py` và gọi ngay đầu mỗi script huấn luyện, notebook hoặc bộ test. Tuyệt đối không rải lệnh đặt seed rời rạc khắp mã nguồn khiến khó kiểm soát khi thay đổi seed.

### Bước 3: Bật Chế độ Deterministic Có Kiểm soát
Đặt `cudnn.deterministic = True`, `cudnn.benchmark = False` và gọi `torch.use_deterministic_algorithms(True, warn_only=True)` để vừa ép hành vi xác định vừa không bị crash đột ngột với một số toán tử GPU đặc biệt. Ghi nhận rõ giới hạn thực tế nếu có sai số dấu phẩy động giữa CPU và GPU (không khẳng định giống nhau từng bit nếu chưa đo thực tế).

### Bước 4: Ghi nhận Đủ Hai Tầng Phiên bản Python & Thư viện trong `requirements.txt`
Phân biệt và ghi cả hai dưới dạng dòng comment trong `requirements.txt` (tuyệt đối không ghi dòng `python==x.y.z` vì sai cú pháp pip): (1) **Yêu cầu Python thật (`Requires-Python`)**: lấy giao khoảng Python tương thích suy ra từ metadata `Requires-Python` của tất cả thư viện đã pin (ví dụ `>=3.12, !=3.14.1`); (2) **Bản đã kiểm chứng (`Verified build`)**: đúng phiên bản trình thông dịch thực tế đã tạo ra kết quả (ví dụ `CPython 3.13.15`).

### Bước 5: Ghi `environment_snapshot.json` cho Mỗi Lần Chạy Thực nghiệm
Ngay khi khởi tạo `RunContext` (`outputs/runs/<run_id>/`), tự động ghi `environment_snapshot.json` chứa thời gian UTC, phiên bản Python đầy đủ, hệ điều hành, thông tin CPU/GPU CUDA, phiên bản từng thư viện chính và mã commit Git hiện tại. `requirements.txt` chỉ là môi trường kỳ vọng; `environment_snapshot.json` mới là bằng chứng thật của môi trường đã sinh ra kết quả.

### Bước 6: Đồng bộ Môi trường Local vs Remote (Kaggle/CI) & Kiểm chứng Chạy lại
Đối chiếu phiên bản thư viện thực tế giữa local và Kaggle/CI; ghi rõ mọi khác biệt ảnh hưởng đến kết quả vào Section 2 của `walkthrough.md`. Chạy thử 2 lần liên tiếp cùng cấu hình để xác nhận loss và metric khớp trong sai số cho phép.

## 5. Deliverables

- Module `src/utils/seed.py` và `src/utils/provenance.py` hoạt động kiểm chứng bằng test.
- `requirements.txt` có comment `Requires-Python` suy ra + bản Python đã test.
- `outputs/runs/<run_id>/environment_snapshot.json` tồn tại ở mọi run.
- Bằng chứng tái lập bằng 1 lệnh (`scripts/reproduce_results.py`).

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| `spec-driven-development`, `source-driven-development` | `test-driven-development`, `kaggle-remote-execution`, `walkthrough-and-experiment-tracking`, `doubt-driven-development` |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Ghi `python==3.13.15` trực tiếp vào `requirements.txt`:** Làm hỏng lệnh `pip install -r requirements.txt` trên mọi máy. Phòng tránh: luôn ghi dưới dạng comment kèm `Requires-Python` ở Bước 4.
- **Quên seed cho Optuna Sampler hoặc DataLoader workers:** Làm thứ tự tìm siêu tham số hoặc batch mỗi lần chạy một khác. Phòng tránh: kiểm kê đầy đủ ở Bước 1.
- **Mặc định môi trường Kaggle giống hệt máy local:** Dẫn đến kết quả lệch hoặc lỗi API khi Kaggle nâng cấp thư viện nền. Phòng tránh: ghi nhận snapshot thực tế trên chính container chạy ở Bước 5.

## 8. Definition of Done

- [ ] Seed được cố định tại một điểm vào duy nhất cho Python, NumPy, PyTorch, CUDA và Sampler.
- [ ] `requirements.txt` ghi đủ cả `Requires-Python` suy ra và bản trình thông dịch đã kiểm chứng.
- [ ] Mỗi run đều sinh `environment_snapshot.json` lưu cùng config và git commit.
- [ ] Chạy lặp lại cho kết quả tái lập trong tolerance đã kiểm chứng.

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"Đặt `torch.manual_seed(42)` là đủ rồi"* -> **Bác bỏ:** Thiếu seed cho NumPy, Python `random`, CUDA all devices, DataLoader worker và Optuna vẫn gây sai lệch kết quả giữa các lần chạy.
- [X] *"Chênh lệch nhẹ giữa hai lần chạy cũng bình thường, xu hướng đúng là được"* -> **Bác bỏ:** Không tái lập được đồng nghĩa không thể phân biệt cải tiến thuật toán thật với nhiễu ngẫu nhiên.
- [X] *"Chỉ cần ghi bản Python máy mình đang chạy là đủ"* -> **Bác bỏ:** Người tái lập cần biết khoảng `Requires-Python` hợp lệ của các package pin chứ không chỉ đúng một bản patch cài trên máy tác giả.
