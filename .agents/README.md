# Framework Quy trình & Skill Hợp nhất (`.agents/`)

Bộ khung điều phối AI Coding Agent hợp nhất từ hai repository `Stock-Forecasting` và `Lab DL`, hỗ trợ trọn vẹn vòng đời phát triển **Software Engineering (Web / API / App)** và **Data Science / Machine Learning / Deep Learning (CV, NLP, Tabular, Time-Series)**.

---

## 1. Vòng đời 8 Giai đoạn & 29 Skills Hợp nhất

```text
 0. ĐIỀU PHỐI --> 1. KHỞI TẠO --> 2. ĐẶC TẢ & RÀNG BUỘC --> 3. KẾ HOẠCH --> 4. XÂY DỰNG & KIỂM THỬ --> 5. GỠ LỖI & KIỂM TOÁN --> 6. THỰC THI TỪ XA & CI --> 7. RÀ SOÁT, BÁO CÁO & SHIP
```

| Nhóm | Số lượng | Các Skill thành phần |
|---|---|---|
| **0. Điều phối & Ngữ cảnh (Meta)** | 2 | `using-skills`, `context-engineering` |
| **1. Khởi tạo, Đặc tả & Kế hoạch** | 5 | `interview-me`, `idea-refine`, `spec-driven-development`, `constraint-driven-development`, `planning-and-task-breakdown` |
| **2. Xây dựng, Kiểm thử & Chất lượng** | 8 | `source-driven-development`, `incremental-implementation`, `test-driven-development`, `doubt-driven-development`, `debugging-and-error-recovery`, `code-review-and-quality`, `code-simplification`, `performance-optimization` |
| **3. Giao diện, Bảo mật & Vận hành (SWE/Ops)** | 8 | `api-and-interface-design`, `frontend-ui-engineering`, `browser-testing-with-devtools`, `security-and-hardening`, `observability-and-instrumentation`, `ci-cd-and-automation`, `deprecation-and-migration`, `shipping-and-launch` |
| **4. Dữ liệu, AI/DL, Tái lập & Thí nghiệm** | 4 | `environment-and-reproducibility`, `time-series-dl-pipeline`, `kaggle-remote-execution`, `walkthrough-and-experiment-tracking` |
| **5. Git, Artifacts & Tài liệu** | 2 | `version-control-and-artifacts`, `documentation-and-adrs` |

---

## 2. Cấu trúc Thư mục `.agents/`

```text
.agents/
|-- README.md                 <-- Tổng quan framework (file này)
|-- AGENTS.md                 <-- Hiến pháp vận hành bắt buộc
|-- checklists/               <-- 4 cổng kiểm tra bắt buộc (Bootstrap, Commit, Remote GPU, Release/Submission)
|-- skills/
|   |-- INDEX.md              <-- Manifest định tuyến nhanh theo Giai đoạn / Triệu chứng / Deliverable
|   +-- <skill-name>/SKILL.md <-- 29 file chuẩn 9 mục theo SKILL_TEMPLATE.md
+-- templates/                <-- Toàn bộ khuôn mẫu tài liệu, báo cáo HTML, slide, code & config
```

---

## 3. Hệ thống Tài liệu Chuẩn hóa

| Tài liệu | Vai trò duy nhất |
|---|---|
| `DESCRIPTION.md` | Đề bài / brief gốc nguyên văn + phạm vi mở rộng đã thống nhất |
| `DEFINE.md` | Đặc tả bài toán, đối tượng sử dụng, Input/Output, Core Features, tiêu chí nghiệm thu |
| `DESIGN.md` | Kiến trúc phân tầng (`L0-L5`), phụ thuộc một chiều, sơ đồ luồng, giao diện API/UI, milestones & rủi ro |
| `CONSTRAINTS.md` | Hợp đồng ngưỡng chất lượng có lệnh kiểm chứng tự động (chống hạ chuẩn âm thầm) |
| `plan-progress.status.md` | Theo dõi quyết định `Confirmed` / `Proposed` / `TBD` và tiến độ các milestone |
| `walkthrough.md` | Tài liệu báo cáo sống duy nhất 3 Section (Spec -> Methods & Experiment Changelog -> Results & ADRs) |
| `internal_changes.md` | Nhật ký gỡ lỗi, sửa code cục bộ (git-ignored, ngoài báo cáo) |

---

## 4. Cách Sử dụng Nhanh

1. Chạy `python scripts/init_project.py` để sinh dự án mới theo chế độ `--mode single` hoặc `--mode monorepo`, chọn domain (`swe`, `ds-cv`, `ds-nlp`, `ds-tabular`, `time-series`, `general`).
2. Khi bắt đầu phiên làm việc với AI Agent, agent đọc `.agents/AGENTS.md` rồi tra `.agents/skills/INDEX.md` để gọi đúng skill cần thiết.
3. Thực hiện đủ 4 cổng checklist trong `.agents/checklists/` tại các thời điểm tương ứng.
