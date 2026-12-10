---
name: performance-optimization
description: Đo lường trước rồi mới tối ưu hiệu năng cho cả ứng dụng phần mềm (truy vấn DB, caching, latency, bundle frontend) lẫn workload AI/DL (DataLoader, vector hóa, AMP FP16, torch.compile, inference).
---

# performance-optimization

## 1. Tổng quan

Tối ưu hóa theo cảm giác trước khi đo đạc là nguồn lãng phí lớn nhất trong kỹ thuật: phần mềm có thể bị chậm ở một truy vấn N+1 nhưng kỹ sư lại đi viết lại hàm tính toán trên RAM; pipeline Deep Learning có thể đang để GPU rảnh rỗi 70% thời gian vì đọc CSV chậm trên CPU nhưng lại đi cắt giảm số lớp mạng.

Skill này thiết lập quy trình tối ưu định hướng bằng số liệu cho hai miền: phía SWE xử lý điểm nghẽn database, mạng, bộ nhớ đệm, bất đồng bộ và hiệu năng giao diện web; phía DS/AI xử lý vector hóa NumPy, throughput `DataLoader`, giảm VRAM và tăng tốc GPU bằng AMP FP16, quantization và `torch.inference_mode()`.

Nguyên lý then chốt: luôn đo baseline trước, tối ưu đúng điểm nghẽn lớn nhất, ghi nhận đánh đổi và chứng minh cải thiện bằng số đo sau tối ưu.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Độ trễ API vượt ngưỡng SLA (p95/p99 cao), phát hiện mẫu N+1 query hoặc kích thước bundle web quá lớn, Core Web Vitals kém.
  - GPU Utilization thấp (< 50%), thời gian mỗi epoch kéo dài bất thường hoặc VRAM hạn chế không đủ batch size hiệu quả.
  - Độ trễ inference mô hình (ms/sample) hoặc đỉnh RAM chưa đạt yêu cầu triển khai.
- **Điều kiện tiên quyết:**
  - Tính năng hoặc pipeline đã chạy đúng về mặt logic và có bộ test giữ đúng hành vi.

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Hệ thống hoặc pipeline đang chạy đúng cùng ngưỡng mục tiêu | Số liệu benchmark/profiling trước tối ưu xác định đúng điểm nghẽn |
| Bộ test xác minh tính đúng đắn | Thay đổi tối ưu đã đo lại cải thiện và ghi nhận rõ đánh đổi (accuracy, RAM, maintainability) |

## 4. Quy trình chi tiết

### Bước 1: Đo lường Baseline và Định vị Điểm nghẽn (Profile First)
Tuyệt đối không tối ưu mù. Với SWE: đo p50/p95/p99 latency, số lượng truy vấn SQL trên một request, profiling CPU/memory, Web Vitals (LCP, INP, CLS) và phân tích bundle. Với DS/AI: đo thời gian nạp 1 batch so với thời gian forward/backward trên GPU, đo GPU utilization, đỉnh VRAM/RAM và thời gian suy luận P50 cho batch `B=1` lẫn batch lớn. Xem thêm các mẫu tối ưu tham khảo trong `references/optimization-patterns.md` (nếu có).

### Bước 2: Tối ưu Tầng Dữ liệu, Truy vấn & I/O (Nhánh SWE / Data Pipeline)
Với Backend/DB: xóa mẫu N+1 bằng eager loading/JOIN/batching, thêm index đúng cột lọc và sắp xếp, thêm phân trang (cursor/offset), áp dụng caching có TTL hợp lý cho dữ liệu đọc nhiều ít đổi và đưa tác vụ nặng sang hàng đợi bất đồng bộ. Với Frontend: tách code (lazy loading), tối ưu ảnh, tránh re-render thừa. Với Data Pipeline: thay vòng lặp Python và `.apply()` chậm bằng vector hóa NumPy hoặc Polars, lưu định dạng cột (Parquet/Feather) thay cho CSV lớn.

### Bước 3: Tối ưu Nạp dữ liệu & Huấn luyện GPU (Nhánh DL)
Tinh chỉnh `DataLoader`: dùng `num_workers` hợp lý (ví dụ 2-4 ở local hoặc 0-2 trên Kaggle để tránh cạn `/dev/shm`), bật `pin_memory=True` và `non_blocking=True` khi đẩy tensor sang GPU, dùng `zero_grad(set_to_none=True)`. Bật Automatic Mixed Precision (`torch.amp.autocast('cuda')` kèm `GradScaler`) để giảm gần 50% VRAM và tăng tốc Tensor Core. Cân nhắc `torch.compile` nếu chuỗi chạy đủ dài để bù thời gian biên dịch lần đầu.

### Bước 4: Tối ưu Runtime Inference & Dấu chân Bộ nhớ
Khóa `model.eval()` và bọc suy luận trong `torch.inference_mode()` để tắt hoàn toàn theo dõi autograd. Nạp trọng số một lần duy nhất lúc khởi động server. Với môi trường hạn chế tài nguyên, đánh giá xuất ONNX hoặc quantization (INT8/FP16) kèm kiểm tra lại sai số metric sau nén.

### Bước 5: Xác nhận Hiệu quả & Ghi nhận Đánh đổi
Chạy lại toàn bộ test đúng đắn và benchmark trên cùng tập dữ liệu/kịch bản đo. Ghi rõ mức chênh lệch trước và sau (ví dụ độ trễ giảm từ X ms xuống Y ms, VRAM giảm bao nhiêu %) và tác động phụ lên độ chính xác hoặc tính tái lập. Nếu tối ưu không cải thiện đáng kể mà làm code rối, gỡ bỏ.

## 5. Deliverables

- Báo cáo số liệu benchmark trước và sau tối ưu (lưu vào `outputs/` hoặc `walkthrough.md`).
- Mã nguồn tối ưu vẫn giữ pass 100% bộ test đúng đắn.
- Ghi chú đánh đổi về bộ nhớ, độ chính xác hoặc độ phức tạp bảo trì.

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| `debugging-and-error-recovery`, `environment-and-reproducibility` | `api-and-interface-design`, `kaggle-remote-execution`, `walkthrough-and-experiment-tracking` |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Tối ưu sớm khi chưa đo (Premature Optimization):** Dành hàng giờ tối ưu đoạn code chỉ chiếm 2% tổng thời gian. Phòng tránh: luôn profile ở Bước 1.
- **Tối ưu làm hỏng tính đúng đắn hoặc gây NaN:** Bật AMP thiếu GradScaler, hoặc cache trả dữ liệu cũ sai quyền truy cập. Phòng tránh: chạy lại toàn bộ test và theo dõi metric ngay sau tối ưu.
- **Đặt `num_workers` quá cao trên container:** Gây tràn `/dev/shm` và chết tiến trình ngẫu nhiên. Phòng tránh: test trên đúng môi trường mục tiêu.

## 8. Definition of Done

- [ ] Đã có số liệu đo đạc điểm nghẽn ban đầu trước khi sửa code.
- [ ] Tối ưu nhắm đúng nút thắt cổ chai thực tế.
- [ ] Đã đo lại sau tối ưu và chứng minh cải thiện thực sự bằng số liệu.
- [ ] Toàn bộ test chức năng vẫn pass và sai lệch độ chính xác (nếu có) nằm trong ngưỡng cho phép.

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"Chắc chắn đoạn vòng lặp này làm chậm, viết lại luôn không cần đo"* -> **Bác bỏ:** Phỏng đoán điểm nghẽn thường sai; 5 phút đo profiling cứu khỏi nhiều giờ tối ưu nhầm chỗ.
- [X] *"Bật hết các cờ tối ưu (compile, AMP, workers=16) cho nhanh tối đa"* -> **Bác bỏ:** Từng cờ đều có điều kiện và chi phí đi kèm (tràn `/dev/shm`, compile lần đầu lâu, bất ổn số học).
- [X] *"Sửa xong thấy cảm giác chạy nhanh hơn hẳn rồi"* -> **Bác bỏ:** Cảm giác không phải bằng chứng kỹ thuật; phải ghi nhận số đo định lượng trước và sau.
