---
name: frontend-ui-engineering
description: Xây dựng giao diện người dùng (Web, React/HTML, Streamlit) đạt chuẩn thẩm mỹ sản phẩm, tuân thủ design system tokens, responsive trên mọi kích thước màn hình và đáp ứng khả năng tiếp cận WCAG.
---

# frontend-ui-engineering

## 1. Tổng quan

Giao diện người dùng là mặt tiền quyết định trải nghiệm và mức độ tin cậy của sản phẩm. Một giao diện sinh vội theo lối mặc định thường mắc các lỗi lặp lại: bảng màu tím tràn lan thiếu chủ đích, khoảng cách tùy hứng không theo hệ số thang đo, thiếu trạng thái tải/rỗng/lỗi, mất tương phản chữ, và vỡ bố cục trên màn hình nhỏ.

Skill này áp đặt kỷ luật kỹ thuật frontend: thiết kế theo Design Tokens thống nhất (`DESIGN_TOKENS.md`), kiến trúc component tách biệt phần lấy dữ liệu và phần hiển thị, hỗ trợ đầy đủ 4 trạng thái (Loading, Empty, Error, Success), tương thích bàn phím và đạt chuẩn responsive.

Nguyên lý then chốt: giao diện chuẩn sản phẩm được dẫn dắt bởi nội dung, dữ liệu thật và hệ thống tokens nhất quán, tuyệt đối không đánh đổi khả năng đọc hiểu và tiếp cận lấy hiệu ứng trang trí.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Xây dựng trang web mới, component UI, báo cáo HTML tương tác hoặc ứng dụng Streamlit (`app.py`).
  - Thiết kế bố cục responsive, quản lý trạng thái giao diện hoặc xử lý biểu đồ tương tác.
  - Sửa lỗi hiển thị, lỗi tràn khung, lỗi tương phản màu hoặc lỗi truy cập bàn phím.
- **Điều kiện tiên quyết:**
  - Đã có luồng người dùng mục tiêu từ `DEFINE.md` và `DESIGN_TOKENS.md` (nếu dự án có hệ thống nhận diện riêng).

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Đặc tả giao diện, dữ liệu thật và bộ `DESIGN_TOKENS.md` | Component / trang UI / Streamlit app sạch, tách biệt trình bày và xử lý |
| Yêu cầu responsive và khả năng tiếp cận | Xử lý đầy đủ 4 trạng thái Loading, Empty, Error, Success và hỗ trợ bàn phím |

## 4. Quy trình chi tiết

### Bước 1: Neo Theo Design System & Tránh Phong cách "AI Generic"
Đọc `DESIGN_TOKENS.md` (nếu có) hoặc thiết lập hệ thống tokens cố định ngay từ đầu cho màu sắc (nền, bề mặt, chữ chính/phụ, semantic status), thang khoảng cách (bội số 4px/8px), bo góc và cấp bậc chữ (`h1` -> `h2` -> `h3` -> `body` -> `caption`, không nhảy cấp). Tuyệt đối không dùng màu sắc làm tín hiệu duy nhất để báo trạng thái thành công/lỗi mà phải kèm text hoặc nhãn rõ nghĩa. Không lạm dụng hiệu ứng kính mờ, glow hoặc gradient sau bảng số liệu dài.

### Bước 2: Tách Kiến trúc Component & Quản lý Trạng thái Tối giản
Với Web/React: đặt mọi file liên quan đến 1 component cạnh nhau, ưu tiên composition hơn là nhồi hàng chục props cấu hình, tách riêng container lấy dữ liệu với presentation component. Chọn tầng quản lý state đơn giản nhất đủ dùng (local state -> lifted state -> URL state cho filter/tab -> server state cache -> global store chỉ khi thực sự cần; tránh truyền props sâu quá 3 cấp). Với Streamlit (`app.py`): tách logic tính toán và suy luận về `src/`, dùng cache phù hợp cho dữ liệu và nạp model, tránh chạy lại tính toán nặng mỗi lần tương tác widget.

### Bước 3: Xử lý Đầy đủ Các Trạng thái Biên (States)
Mọi màn hình hoặc widget có dữ liệu động bắt buộc phải xử lý tường minh 4 trạng thái: Loading (dùng skeleton hoặc progress rõ ràng), Empty (thông báo có hướng dẫn hành động tiếp, không để màn hình trắng), Error (thông báo nguyên nhân dễ hiểu kèm nút thử lại, không lộ stack trace thô) và Success. Với giao diện AI/Dữ liệu, phân biệt rõ vùng dữ liệu lịch sử đã có thực tế với vùng dự báo tương lai hoặc dữ liệu minh họa.

### Bước 4: Đảm bảo Khả năng Tiếp cận (WCAG 2.1 AA) & Bàn phím
Mọi phần tử tương tác phải là `<button>` hoặc `<a href>` chuẩn (tránh gắn `onClick` vào `<div>` không focus được), có `aria-label` cho nút chỉ có icon, gán `<label htmlFor>` cho mọi input, quản lý focus khi mở/đóng hộp thoại modal và bảo đảm độ tương phản chữ thường đạt tối thiểu 4.5:1 (chữ lớn 3:1).

### Bước 5: Kiểm tra Responsive & Tiếng Việt Chuẩn
Thiết kế theo hướng mobile-first và kiểm tra thực tế ở các mức bề rộng phổ biến (320px, 768px, 1024px, 1280px/1440px). Đảm bảo font chữ (như Be Vietnam Pro hoặc font hệ thống) hiển thị đủ dấu Tiếng Việt, bảng số liệu dùng `tabular-nums` thẳng cột và không tràn ngang.

## 5. Deliverables

- Mã nguồn UI / Streamlit / HTML report sạch, tuân thủ `DESIGN_TOKENS.md`.
- Giao diện xử lý đủ Loading, Empty, Error, Success và không tràn bố cục ở desktop lẫn mobile.
- Bằng chứng kiểm tra hiển thị thực tế qua trình duyệt (`browser-testing-with-devtools`).

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| `api-and-interface-design`, `spec-driven-development` | `browser-testing-with-devtools`, `code-review-and-quality`, `shipping-and-launch` |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Dùng chữ giả hoặc số giả để làm đẹp layout:** Che giấu lỗi tràn chữ hoặc bảng lệch cột khi gặp dữ liệu thật. Phòng tránh: thử với dữ liệu thật dài/ngắn cực đoan ngay khi dựng UI.
- **Component phình to hàng trăm dòng:** Gộp gọi API, lọc dữ liệu và render HTML vào cùng 1 file. Phòng tránh: tách nhỏ theo trách nhiệm ở Bước 2.
- **Bỏ quên trạng thái lỗi và rỗng:** Chỉ thiết kế màn hình khi có dữ liệu đẹp. Phòng tránh: kiểm đủ 4 trạng thái ở Bước 3.

## 8. Definition of Done

- [ ] Giao diện bám đúng hệ thống màu, font và spacing tokens của dự án.
- [ ] Xử lý đủ trạng thái Loading, Empty, Error và thành công với dữ liệu thật.
- [ ] Thao tác được bằng bàn phím, tương phản đủ đọc và đúng thứ tự heading.
- [ ] Hiển thị sạch không tràn ngang trên mobile (320px/390px) và desktop (1280px/1440px).

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"Đây chỉ là bản demo/prototype nên khỏi cần responsive và trạng thái lỗi"* -> **Bác bỏ:** Prototype thường trở thành bản trình bày hoặc nền tảng cho sản phẩm thật; dựng chuẩn ngay từ đầu rẻ hơn sửa lại gấp 3 lần.
- [X] *"Chữ hơi nhỏ hay hơi nhạt chút nhưng nhìn vẫn thấy"* -> **Bác bỏ:** Khi trình chiếu trên máy chiếu hoặc thiết bị di động, độ tương phản kém sẽ làm người dùng không đọc được số liệu.
- [X] *"Tự chọn màu tím/gradient cho nổi bật dù khác DESIGN_TOKENS"* -> **Bác bỏ:** Phá vỡ nhận diện thị giác thống nhất và làm bảng biểu khoa học bị nhiễu mắt.
