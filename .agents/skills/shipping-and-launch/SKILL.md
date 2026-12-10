---
name: shipping-and-launch
description: Chuẩn bị và thực thi phát hành phần mềm hoặc dịch vụ AI lên môi trường production an toàn thông qua pre-launch checklist, feature flag, staged canary rollout, giám sát error budget và kế hoạch rollback.
---

# shipping-and-launch

## 1. Tổng quan

Đưa sản phẩm lên production không chỉ là bấm nút deploy mà là bảo đảm quá trình phát hành có thể quan sát được, tăng dần mức độ tiếp xúc rủi ro và luôn có đường lùi tức thời. Phát hành lớn toàn bộ một lúc mà thiếu theo dõi và không có kế hoạch rollback là con đường ngắn nhất dẫn tới sự cố nghiêm trọng kéo dài.

Skill này tổng hợp cổng kiểm tra toàn diện trước khi launch (Chất lượng code, Bảo mật, Hiệu năng, Accessibility, Hạ tầng, Tài liệu), chiến lược tách Deploy khỏi Release bằng Feature Flag, quy trình Canary Rollout theo ngưỡng định lượng (Xanh/Vàng/Đỏ), quản trị Error Budget và bản kế hoạch Rollback bắt buộc.

Nguyên lý then chốt: mọi bản phát hành đều phải đảo ngược được (reversible), quan sát được (observable) và tung ra tăng dần theo ngưỡng dữ liệu thực tế.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Triển khai tính năng hoặc dịch vụ mới lên production lần đầu tiên.
  - Phát hành thay đổi lớn ảnh hưởng tới người dùng cuối, dữ liệu hoặc mô hình serving.
  - Cần lập kế hoạch staged rollout, kiểm tra pre-launch hoặc chuẩn bị kịch bản rollback.
- **Điều kiện tiên quyết:**
  - Code đã qua `code-review-and-quality`, `security-and-hardening`, `observability-and-instrumentation` và pass CI.

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Bản build/release ứng viên đã pass CI và review | Kết quả hoàn thành Pre-Launch Checklist 6 nhóm |
| Ngưỡng SLO/Error budget và telemetry dashboard | Kế hoạch Canary Rollout (5% -> 25% -> 50% -> 100%) kèm ngưỡng dừng/rollback |
| | Tài liệu Rollback Plan đã kiểm chứng đường lùi |

## 4. Quy trình chi tiết

### Bước 1: Hoàn tất Pre-Launch Checklist 6 Nhóm
Xác nhận toàn bộ 6 nhóm đạt trạng thái xanh trước khi mở lưu lượng: (1) **Code Quality**: toàn bộ unit/integration/E2E pass, build sạch, không còn debug log thừa hoặc TODO chặn launch; (2) **Security**: không lộ secret, dependency audit không còn lỗi Critical/High chưa xử lý, validation biên, auth/authz, CORS và rate limit đầy đủ; (3) **Performance**: Web Vitals tốt, không N+1 query, DB có index, caching đúng chỗ; (4) **Accessibility**: điều hướng bàn phím, WCAG 2.1 AA contrast, modal focus chuẩn; (5) **Infrastructure**: biến môi trường, DB migration, SSL/DNS, health check `/health` trả 200; (6) **Documentation**: cập nhật README, API docs, ADRs, Changelog.

### Bước 2: Tách Deploy khỏi Release bằng Feature Flag
Đưa code lên production với feature flag ở trạng thái TẮT để kiểm tra an toàn triển khai và healthcheck trước. Bật thử cho nhóm nội bộ/beta trước khi mở cho người dùng ngoài. Mỗi feature flag phải có người phụ trách và ngày hết hạn dọn bỏ (thường trong vòng 2 tuần sau khi mở 100%); không lồng ghép nhiều feature flag chồng lên nhau và phải test cả 2 trạng thái bật/tắt trong CI.

### Bước 3: Thực thi Staged Canary Rollout Theo Ngưỡng Định lượng
Triển khai tuần tự qua Staging (smoke test) -> Production (flag OFF) -> Nội bộ -> Canary 5% -> 25% -> 50% -> 100%. Tại mỗi chặng, theo dõi bảng ngưỡng quyết định: **Xanh (Tiến tiếp)** khi tỷ lệ lỗi trong khoảng +10% baseline, độ trễ p95 trong +20%, không có JS error mới, chỉ số nghiệp vụ ổn định; **Vàng (Tạm giữ để điều tra)** khi tỷ lệ lỗi tăng 10-100%, độ trễ p95 tăng 20-50% hoặc tốc độ tiêu hao Error Budget tăng đột biến; **Đỏ (Rollback ngay lập tức)** khi tỷ lệ lỗi gấp > 2x baseline, độ trễ p95 tăng > 50% hoặc phát hiện lỗi toàn vẹn dữ liệu/bảo mật.

### Bước 4: Quản trị Cổng Error Budget
Kiểm tra phần ngân sách lỗi (Error Budget) còn lại của dịch vụ: còn > 20% thì phát hành bình thường; còn 0-20% thì chỉ rollout chậm các thay đổi ít rủi ro; đã cạn 0% thì đóng băng toàn bộ tính năng mới để tập trung khôi phục độ tin cậy cho đến khi ngân sách phục hồi.

### Bước 5: Kích hoạt & Kiểm chứng Rollback Plan + Post-Launch Verification
Viết sẵn Rollback Plan trước khi deploy: điều kiện kích hoạt, lệnh lùi nhanh (tắt feature flag trong < 1 phút hoặc redeploy bản cũ < 5 phút kèm xử lý DB nếu có) và thời gian ước tính. Trong 1 giờ đầu sau phát hành: xác nhận `/health` trả 200, kiểm tra dashboard lỗi và p95/p99 latency, chạy tay luồng người dùng quan trọng nhất và xác nhận log đang chảy bình thường.

## 5. Deliverables

- Pre-Launch Checklist 6 nhóm đã đánh dấu kiểm chứng đầy đủ.
- Kế hoạch Canary Rollout và tài liệu Rollback Plan sẵn sàng thực thi.
- Xác nhận giám sát sau launch ổn định (Post-Launch Verification).

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| `ci-cd-and-automation`, `observability-and-instrumentation`, `security-and-hardening`, `browser-testing-with-devtools` | `deprecation-and-migration` (dọn flag/hệ cũ sau rollout), `documentation-and-adrs` |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Bung tính năng 100% người dùng ngay lập tức:** Khi gặp lỗi sẽ ảnh hưởng toàn bộ hệ thống cùng lúc. Phòng tránh: dùng feature flag và canary rollout ở Bước 2-3.
- **Không có kế hoạch rollback khi lỗi DB đi kèm:** Lùi code nhưng database không tương thích ngược. Phòng tránh: chuẩn bị đường lùi DB theo `deprecation-and-migration` trước khi launch.
- **Deploy xong bỏ đi không theo dõi 1 giờ đầu:** Để người dùng tự phát hiện sự cố trước đội kỹ thuật. Phòng tránh: theo dõi liên tục theo Bước 5.

## 8. Definition of Done

- [ ] Toàn bộ 6 mục trong Pre-Launch Checklist đã đạt.
- [ ] Rollback Plan được viết rõ với điều kiện kích hoạt và thời gian hoàn tác dự kiến.
- [ ] Chính sách Error Budget đã được kiểm tra và tuân thủ.
- [ ] Sau deploy đã xác nhận `/health` 200, tỷ lệ lỗi/độ trễ bình thường, log chạy ổn định và luồng chính hoạt động trơn tru.

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"Trên staging chạy ngon rồi, bung 100% lên production luôn cho nhanh"* -> **Bác bỏ:** Production có dữ liệu thật, lưu lượng thật và tình huống biên khác hẳn staging; canary giúp khoanh vùng rủi ro ở 5%.
- [X] *"Thêm feature flag mất công quá, cứ merge thẳng"* -> **Bác bỏ:** Khi tính năng mới làm lỗi dây chuyền, tắt một flag mất dưới 1 phút thay vì phải vội vã revert và build lại.
- [X] *"Lùi phiên bản (rollback) là thừa nhận thất bại"* -> **Bác bỏ:** Rollback nhanh bảo vệ người dùng và dữ liệu là phản ứng kỹ thuật có trách nhiệm; cố giữ bản lỗi mới là thất bại.
