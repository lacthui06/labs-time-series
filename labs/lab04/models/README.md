# Models & Checkpoints

Thư mục lưu trữ manifest mô hình (`model_manifest.json`) và trọng số bàn giao nhẹ được phép đưa lên Git (nếu dự án có whitelist tường minh). Mặc định mọi file trọng số nặng (`*.pt`, `*.pth`, `*.ckpt`, `*.onnx`, `*.safetensors`, `*.pkl`) bị bỏ qua bởi `.gitignore` và lưu cục bộ trong `outputs/runs/<run_id>/models/`.

## Hợp đồng Checkpoint
- Lưu kèm metadata: `model_name`, `run_id`, `input_shape` / `schema`, `metrics`, `sha256`.
- Kiểm chứng Parity: tải lại checkpoint và xác nhận sai số trên tập kiểm thử nằm trong tolerance.
