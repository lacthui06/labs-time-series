# Checklist — Trước khi Đẩy lên Remote GPU (Kaggle / Cloud)

Cổng kiểm tra bắt buộc trước khi chuyển thực thi từ máy cục bộ lên Kaggle GPU hoặc Cloud GPU, nhằm tránh đốt GPU quota vào một pipeline còn lỗi.

---

## 1. Xác thực Cục bộ (Local Verification)
- [ ] Toàn bộ test liên quan trong `tests/` pass 100% cục bộ (`pytest tests/ -q`).
- [ ] Bài test **1-Batch Sanity Overfit** đã pass cục bộ: loss giảm về sát 0 trên mini-batch nhỏ (4-8 mẫu), không lỗi dimension hoặc gradient NaN.
- [ ] Đã đánh giá workload và xác nhận lý do cần chạy Remote GPU (không tự chuyển lên cloud nếu local CPU/GPU đã đủ theo ngân sách).

## 2. Tái lập & Môi trường (Reproducibility)
- [ ] Seed được cố định tại một điểm vào duy nhất (`src/utils/seed.py`) cho `random`, `numpy`, `torch` và CUDA.
- [ ] `Requires-Python` và phiên bản thư viện chính đã ghi trong `requirements.txt`.
- [ ] Có cơ chế ghi `outputs/runs/<run_id>/environment_snapshot.json` ngay trên container thực thi để ghi nhận chính xác phiên bản Python/PyTorch/GPU thực tế.

## 3. Đường dẫn, Dữ liệu & Secret trên Môi trường Từ xa
- [ ] Tách bạch đường dẫn đọc (`/kaggle/input/` chỉ đọc) và đường dẫn ghi (`/kaggle/working/`). Không cố ghi file vào vùng read-only.
- [ ] Cơ chế nạp dữ liệu tự động xử lý được môi trường trắng tinh (Clean Slate Data Trap: tự tải hoặc mount dataset, không giả định đã có sẵn `data/` như máy local).
- [ ] Đã bật Internet trong cài đặt notebook/job nếu cần tải pretrained weights hoặc dataset công khai.
- [ ] Mọi token/API key đọc qua Secret Manager (`UserSecretsClient` hoặc env), tuyệt đối không hard-code và không in ra stdout/output cell.

## 4. Tài nguyên & Runtime An toàn
- [ ] `DataLoader` đặt `num_workers` ở mức an toàn (0 hoặc 2) để tránh lỗi bus error do tràn `/dev/shm`.
- [ ] Bật `pin_memory=True` và cân nhắc `torch.amp.autocast('cuda')` (FP16) phù hợp giới hạn VRAM (ví dụ 15GB trên T4).
- [ ] Các hàm vẽ biểu đồ trong `src/` trả về đối tượng `fig` để notebook vừa lưu file vừa gọi `plt.show()`.
- [ ] Đã rà toàn bộ biến ở Cell cuối cùng (đóng gói/nén artifacts) để tránh `NameError` làm hỏng phiên chạy ngầm Save & Run All.

## 5. Kế hoạch Thu hoạch & Đồng bộ Kết quả
- [ ] Đã commit và push phiên bản code mới nhất lên Git trước khi mở phiên Kaggle.
- [ ] Hiểu rõ file `.ipynb` tương tác do trình duyệt Kaggle quản lý (không nằm sẵn trên đĩa `/kaggle/working/`): phải tải xuống qua Download Notebook / Save Version rồi mới commit vào `notebooks/`.
- [ ] Chỉ đưa evidence đã rà riêng tư vào `outputs/published/` qua `scripts/publish_artifacts.py`; giữ run gốc ở local.
