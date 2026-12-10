---
name: api-and-interface-design
description: Thiết kế và triển khai giao diện module nội bộ, REST/GraphQL API và dịch vụ inference mô hình AI (FastAPI/Streamlit) với hợp đồng dữ liệu chặt chẽ, xác thực đầu vào và quản lý vòng đời an toàn.
---

# api-and-interface-design

## 1. Tổng quan

Ranh giới giao diện (API endpoint, schema request/response, hàm public giữa các tầng `src/`) là cam kết lâu dài với mọi thành phần gọi vào nó. Một giao diện thiết kế vội vàng làm rò rỉ chi tiết cài đặt nội bộ, thiếu xác thực đầu vào hoặc thay đổi chữ ký tùy tiện sẽ khiến cả frontend, người dùng và các module khác sụp đổ theo (Định luật Hyrum).

Trong các dự án AI/DL, cầu nối giữa notebook/checkpoint và sản phẩm thực tế là dịch vụ inference (FastAPI hoặc giao diện Streamlit). Thất bại phổ biến nhất là nạp lại trọng số trong mỗi request gây chậm hàng giây, thiếu xử lý input dị dạng gây crash 500, hoặc tiền xử lý ở API lệch với lúc train (train/serve skew).

Nguyên lý then chốt: thiết kế hợp đồng rõ ràng ở ranh giới trước khi cài đặt, nạp tài nguyên mô hình một lần lúc khởi động, xác thực mọi dữ liệu đi qua biên và giữ khả năng tiến hóa tương thích ngược.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Thiết kế module public API hoặc ranh giới giữa các tầng `L0` đến `L5` trong `DESIGN.md`.
  - Xây dựng REST/GraphQL endpoint mới hoặc đóng gói checkpoint AI thành dịch vụ FastAPI / giao diện Streamlit.
  - Cần định nghĩa Pydantic / TypeScript / OpenAPI contract giữa backend và frontend.
- **Điều kiện tiên quyết:**
  - Đã có yêu cầu nghiệp vụ trong `DEFINE.md` hoặc checkpoint mô hình đã qua kiểm chứng save/load.

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Yêu cầu nghiệp vụ hoặc hợp đồng input/output của mô hình | Schema Request/Response chặt chẽ (Pydantic/Zod/OpenAPI) và chữ ký hàm chuẩn |
| Checkpoint mô hình và pipeline tiền xử lý chuẩn từ `src/` | Dịch vụ API/Inference với `/health`, `/metadata`, `/predict` (hoặc CRUD endpoints) |
| | Bộ test hợp đồng kiểm tra thành công, lỗi 4xx và tính nhất quán |

## 4. Quy trình chi tiết

### Bước 1: Định nghĩa Hợp đồng Trước khi Cài đặt (Contract-First)
Chốt rõ kiểu dữ liệu, trường bắt buộc, giới hạn miền giá trị, phân trang (cho danh sách), idempotency (cho thao tác ghi quan trọng) và cấu trúc phản hồi lỗi thống nhất (error code, message, field details). Không trả về trực tiếp đối tượng thô của database hay stack trace nội bộ.

### Bước 2: Quản lý Vòng đời Tài nguyên & Chống Train/Serve Skew (Nhánh AI Serving)
Sử dụng lifespan context manager (hoặc cache khởi tạo một lần của framework) để nạp trọng số mô hình (`.pt`, `.onnx`, `.pkl`) và scaler state đúng một lần lúc khởi động ứng dụng, tuyệt đối không nạp lại trong mỗi request. Dùng chính hàm tiền xử lý trong `src/datasets/` (single source of truth) để loại bỏ train/serve skew.

### Bước 3: Thiết kế Endpoint Chuẩn & Xác thực Biên
Dùng Pydantic / schema validator để chặn dữ liệu sai kiểu, thiếu trường, NaN hoặc vượt biên ngay tại cổng vào và trả về mã HTTP 400/422 rõ nghĩa. Với dịch vụ mô hình AI, cung cấp tối thiểu 3 endpoint: `GET /health` (trả trạng thái server và xác nhận model đã nạp sẵn sàng), `GET /metadata` (tên mô hình, phiên bản, metric, thông số đầu vào) và `POST /predict` (trả dự đoán, độ tin cậy nếu có, và độ trễ xử lý ms).

### Bước 4: Quản lý Phiên bản & Tính Tương thích Ngược
Giữ giao diện tối giản: chỉ thêm trường tùy chọn hoặc mở rộng hành vi theo hướng additive; không tự ý đổi tên trường, đổi kiểu dữ liệu hay thay đổi ý nghĩa trường hiện có trên cùng phiên bản API. Khi buộc phải phá vỡ hợp đồng cũ, đánh dấu deprecated và chuyển sang `deprecation-and-migration`.

### Bước 5: Kiểm thử Hợp đồng & Tải Thực tế
Kiểm tra dịch vụ khởi động thành công, `/health` trả 200 kèm trạng thái model loaded, `/predict` trả đúng định dạng trên mẫu hợp lệ, từ chối sạch sẽ payload lỗi (422) và đạt ngưỡng độ trễ đề ra.

## 5. Deliverables

- Tài liệu hợp đồng API / chữ ký module trong `DESIGN.md` hoặc `docs/engineering/`.
- Mã nguồn API/Interface sạch trong `src/predict/` hoặc `src/api/`.
- Test tự động kiểm tra happy path, validation error (4xx), healthcheck và save/load parity.

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| `spec-driven-development`, `code-simplification`, `performance-optimization` | `security-and-hardening`, `test-driven-development`, `browser-testing-with-devtools`, `documentation-and-adrs` |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Nạp lại model ở mỗi lượt gọi `/predict`:** Làm độ trễ tăng từ vài ms lên vài giây và cạn bộ nhớ. Phòng tránh: nạp một lần lúc startup ở Bước 2.
- **Viết lại tiền xử lý riêng cho API/App:** Sai thứ tự transform hoặc sai scaler bounds so với lúc train. Phòng tránh: import trực tiếp module `src/datasets/`.
- **Endpoint list không có phân trang:** Làm sập server hoặc trình duyệt khi dữ liệu phình to. Phòng tránh: luôn giới hạn `limit/cursor` ngay từ thiết kế ban đầu.
- **Trả HTTP 500 hoặc stack trace khi client gửi sai dữ liệu:** Lộ chi tiết nội bộ và gây khó debug cho client. Phòng tránh: validate bằng schema ở Bước 3.

## 8. Definition of Done

- [ ] Hợp đồng Request/Response (hoặc chữ ký module) được định nghĩa tường minh và kiểm tra tại biên.
- [ ] Mô hình và scaler (nếu là AI API) chỉ được nạp một lần khi khởi động và dùng chung pipeline tiền xử lý với lúc train.
- [ ] Các endpoint `/health`, `/metadata` và nghiệp vụ chính hoạt động đúng và xử lý lỗi 4xx rõ ràng.
- [ ] Đã kiểm thử tự động thành công và xác minh độ trễ thực tế.

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"Nạp model trong hàm predict cho gọn, ít người dùng mà"* -> **Bác bỏ:** Nạp mỗi request làm sập hiệu năng và tốn bộ nhớ không cần thiết; dùng lifespan mất chưa tới 10 dòng code.
- [X] *"Backend tự tin client sẽ gửi đúng format"* -> **Bác bỏ:** Mọi biên hệ thống đều phải xem dữ liệu ngoài là không tin cậy và validate chặt bằng schema.
- [X] *"Thay đổi tên field nhanh thôi, sửa ở cả frontend luôn là xong"* -> **Bác bỏ:** Làm gãy các client, test cũ hoặc script đang tích hợp; phải giữ tương thích hoặc migrate theo quy trình.
