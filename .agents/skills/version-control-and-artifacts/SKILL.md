---
name: version-control-and-artifacts
description: Quản lý phiên bản Git (trunk-based/feature branches, atomic commits, semantic versioning, changelog) và kỷ luật artifact (tách outputs/runs khỏi outputs/published, .gitignore chặt chẽ, bảo vệ secret, đưa notebook có output lên Git).
---

# version-control-and-artifacts

## 1. Tổng quan

Với tốc độ sinh code và artifact cao của quy trình có AI hỗ trợ, Git vừa là lưới an toàn giúp hoàn tác tức thời (Save Point Pattern), vừa là hồ sơ lịch sử kỹ thuật. Tuy nhiên, các dự án kết hợp SWE và DS/AI rất dễ gặp 4 sự cố đặc thù: repository phình to vĩnh viễn vì lỡ commit trọng số `.pt` hoặc dataset `.csv` nặng; lịch sử commit hỗn tạp nhiều mối quan tâm không thể revert; rò rỉ token/secret hoặc đường dẫn cá nhân ra remote; và công bố nhầm run cũ hoặc thiếu bằng chứng khi clone về máy mới.

Skill này hợp nhất kỷ luật Git Engineering (Trunk-Based nhánh ngắn, Atomic Commits, Worktrees cho luồng song song, Semantic Versioning & Changelog) với Artifact Hygiene của DS/AI (tách `outputs/runs/` local khỏi `outputs/published/` chọn tường minh qua `config/publication.json`).

Nguyên lý then chốt: Git chỉ lưu mã nguồn, cấu hình, kiểm thử, tài liệu, notebook có output và bằng chứng nhẹ đã kiểm duyệt; mọi dữ liệu thô, checkpoint nặng, log gỡ lỗi cục bộ và bí mật hệ thống nằm ngoài Git.

## 2. Khi nào kích hoạt (Triggers)

- **Dấu hiệu kích hoạt:**
  - Khởi tạo `.gitignore`, chia nhánh làm việc, xử lý working tree lộn xộn hoặc tách công việc thành các atomic commits.
  - Chuẩn bị xuất bản evidence từ `outputs/runs/<run_id>/` sang `outputs/published/` bằng script.
  - Chuẩn bị commit, mở PR, đưa notebook đã chạy có output lên Git hoặc cắt bản phát hành (tag + changelog).
  - Xử lý sự cố lỡ commit file nặng hoặc lộ secret.
- **Điều kiện tiên quyết:**
  - Repository Git đã khởi tạo và có `.agents/checklists/pre_commit.md`.

## 3. Hợp đồng Input / Output

| Input (nhận vào) | Output (trả ra) |
|---|---|
| Các thay đổi mã nguồn, tài liệu và artifact sinh ra sau khi chạy | Lịch sử commit nguyên tử, thông điệp rõ `type: summary` giải thích lý do |
| `config/publication.json` chỉ định `run_id` tường minh | Bộ `outputs/published/` sạch secret/đường dẫn cá nhân, kèm `provenance.json` và checksum |
| | Nhánh/Tag sạch đồng bộ với remote và vượt qua checklist `pre_commit.md` |

## 4. Quy trình chi tiết

### Bước 1: Phân nhánh Ngắn hạn & Mô hình Lưu điểm (Save Point Pattern)
Ưu tiên phát triển theo nhánh chính luôn sẵn sàng chạy (`main`), tách nhánh ngắn hạn cho từng tính năng/bản sửa (`feature/<ten>`, `fix/<ten>`, `refactor/<ten>`, `chore/<ten>`) và hợp nhất lại trong vòng 1-3 ngày; khi cần làm song song nhiều luồng độc lập, dùng `git worktree`. Tuân thủ chu kỳ: Làm lát cắt nhỏ -> Pass test -> Commit lưu điểm -> Làm lát cắt tiếp. Nếu lát cắt mới làm gãy hệ thống và đi lạc hướng, quay lui an toàn về mốc xanh gần nhất.

### Bước 2: Phân loại File Thuộc Git vs Ngoài Git & Duy trì `.gitignore`
Phân tách rạch ròi 2 nhóm trước khi stage: (1) **Thuộc Git**: source code `src/`, `app.py`, `scripts/`, `tests/`, `config/`, tài liệu `.md`, `.ipynb` đã chạy sạch có output, hình biểu đồ `.png` và bảng CSV/JSON tổng hợp nhỏ trong `outputs/published/`; (2) **Ngoài Git (`.gitignore`)**: raw/processed data lớn, checkpoint nặng (`*.pt`, `*.pth`, `*.ckpt`, `*.onnx`, `*.safetensors`, `*.pkl` — trừ trường hợp deliverable siêu nhẹ được whitelist tường minh trong `.gitignore`), `outputs/runs/`, raw console log, `internal_changes.md`, `.env`, `kaggle.json`, `node_modules/`. Cập nhật `.gitignore` ngay khi phát sinh định dạng artifact mới.

### Bước 3: Xuất bản Evidence Có Chọn lọc (`outputs/published/`)
Bảo toàn thư mục gốc `outputs/runs/<run_id>/` (chứa config, `environment_snapshot.json`, status, console log, manifest). Chạy `scripts/publish_artifacts.py` đọc danh sách `run_id` khai báo tường minh trong `config/publication.json` (tuyệt đối không tự lấy ngầm run mới nhất). Bộ xuất bản gồm toàn bộ ảnh của các run chính đã chọn, bảng metrics tổng hợp, lịch sử/trials, cấu hình/scaler, predictions/split nhỏ đã kiểm tra, `provenance.json` và checksums; không đưa trọng số nặng, prepared dataset lớn hay `REPORT.md` vào `outputs/published/`. Rà khử sạch đường dẫn user OS và secret trong bản xuất (giữ nguyên bản gốc local). Xác minh các đường dẫn trong `walkthrough.md` mở được ngay sau khi clone.

### Bước 4: Đưa Notebook Đã Chạy lên Git Đúng Cách
Kiểm tra file `.ipynb` đã lưu đầy đủ bảng và biểu đồ output sau khi chạy sạch (ở local hoặc tải từ Kaggle UI), không để cell chứa token, đường dẫn cá nhân nhạy cảm hay cell code dài dư thừa.

### Bước 5: Tạo Atomic Commit & Thông điệp Rõ Lý do
Mỗi commit làm đúng một việc logic (lý tưởng ~100-300 dòng, tách riêng commit `refactor:` khỏi `feat:`, tách formatting khỏi behavior change). Viết tiêu đề theo chuẩn `<type>: <mô tả ngắn mệnh lệnh>` (`feat`, `fix`, `refactor`, `test`, `docs`, `chore`) kèm phần thân giải thích *tại sao* thay đổi nếu cần. Không dùng các thông điệp mơ hồ như `"update"`, `"fix bug"`, `"misc"`.

### Bước 6: Kiểm tra Trước khi Commit (`pre_commit.md`) & Xử lý Sự cố
Luôn chạy `git diff --staged --stat` và kiểm tra Diff không chứa chuỗi giống token/password, không emoji, không file tạm, và chạy lại test trên thay đổi cuối trước khi commit. Nếu lỡ commit secret hoặc file nặng khi chưa push: hoàn tác commit cục bộ và bỏ khỏi staging; nếu đã push lên remote: xoay vòng/thu hồi secret ngay lập tức trước khi dọn lịch sử (không tự ý `force-push` nếu chưa báo cáo rõ rủi ro cho người dùng).

### Bước 7: Đánh Phiên bản & Changelog (Khi Phát hành cho Người dùng/Hệ thống Ngoài)
Áp dụng Semantic Versioning (`MAJOR.MINOR.PATCH` phản ánh đúng tính tương thích ngược), gắn annotated git tag (`git tag -a vX.Y.Z`) làm nguồn sự thật duy nhất cho số phiên bản, và cập nhật `CHANGELOG.md` nhóm theo tác động người dùng (`Added / Changed / Fixed / Deprecated / Removed / Security`) ngay trong cùng lượt thay đổi.

## 5. Deliverables

- `.gitignore` chặt chẽ bao phủ mọi dữ liệu/checkpoint/log cục bộ và whitelist chuẩn `outputs/published/`.
- Bộ `outputs/published/` sạch, có `provenance.json` và checksums khớp với `config/publication.json`.
- Lịch sử Git sạch gồm các atomic commit rõ nghĩa, notebook có output và tag release (nếu phát hành).

## 6. Bàn giao (Handoff)

| Skill trước (upstream) | Skill sau (downstream) |
|---|---|
| `code-simplification`, `code-review-and-quality`, `kaggle-remote-execution`, `walkthrough-and-experiment-tracking` | `documentation-and-adrs`, `shipping-and-launch`, `using-skills` (hoàn tất chu kỳ) |

## 7. Chế độ thất bại thường gặp (Failure Modes)

- **Commit file `.pt` hoặc raw `.csv` vào Git:** Làm repo nặng hàng trăm MB vĩnh viễn dù sau đó có thêm vào `.gitignore` (vì `.gitignore` không tự xóa file đã nằm trong lịch sử). Phòng tránh: kiểm tra `git status` và `git diff --staged --stat` ở Bước 6.
- **Lộ đường dẫn OS nội bộ hoặc secret trong notebook/published JSON:** Phòng tránh: dùng `relpath_str()` và rà kiểm ở Bước 3-4.
- **Tự chọn run mới nhất ngầm khi publish:** Làm lệch số liệu giữa báo cáo và artifact xuất bản. Phòng tránh: chốt run ID tường minh trong `config/publication.json`.

## 8. Definition of Done

- [ ] Toàn bộ checklist `.agents/checklists/pre_commit.md` đều đạt.
- [ ] `outputs/published/` được xuất từ `config/publication.json` với `provenance.json`, sạch secret và đường dẫn nội bộ.
- [ ] Không có checkpoint nặng, raw data, `internal_changes.md` hoặc file tạm trong staging.
- [ ] Các commit tách bạch hợp lý, message rõ `type` và lý do thay đổi.
- [ ] Trạng thái `git status` sạch và nhánh cục bộ đồng bộ đúng với kỳ vọng người dùng.

## 9. Chống biện minh (Anti-Rationalization)

- [X] *"File checkpoint này có mấy chục MB thôi, push luôn cho đồng đội dễ tải"* -> **Bác bỏ:** Trọng số cập nhật qua nhiều lần chạy sẽ phá hỏng tốc độ clone và lịch sử Git; dùng `outputs/runs/` local hoặc Release/Storage ngoài.
- [X] *"Gộp hết mọi sửa đổi trong ngày vào một commit `update all` cho gọn"* -> **Bác bỏ:** Một commit khổng lồ trộn nhiều mục đích không thể `git bisect` hay `git revert` an toàn khi phát sinh lỗi.
- [X] *"Thêm vào `.gitignore` là file cũ tự biến mất khỏi repo"* -> **Bác bỏ:** `.gitignore` chỉ bỏ qua file chưa tracked; file đã từng commit vẫn nằm nguyên trong lịch sử Git.
