# SKILL INDEX — Bảng Định tuyến Nhanh 29 Skills Hợp nhất

Agent đọc file này đầu tiên để xác định đúng skill và playbook cần kích hoạt theo giai đoạn, triệu chứng hoặc sản phẩm đầu ra, không cần quét toàn bộ thư mục `.agents/skills/`.

---

## 1. Bảng Định tuyến 29 Skills theo Giai đoạn

### 0. Tầng Điều phối & Ngữ cảnh (Meta)
| Skill | Kích hoạt khi | Giai đoạn |
|---|---|---|
| `using-skills` | Bắt đầu phiên làm việc, cần phân loại bài toán (SWE/DS-AI) và điều phối chuỗi skill | Xuyên suốt |
| `context-engineering` | Thiết lập rules/context, chất lượng agent giảm do context dài, chuyển tác vụ lớn | Xuyên suốt |

### 1. Khởi tạo, Đặc tả, Ràng buộc & Kế hoạch (Define & Plan)
| Skill | Kích hoạt khi | Giai đoạn |
|---|---|---|
| `idea-refine` | Ý tưởng còn mơ hồ, cần brainstorm phương án, chọn dataset/stack khả thi | Khởi tạo |
| `interview-me` | Yêu cầu thiếu metric, phân bố dữ liệu, người dùng, hoặc ràng buộc compute/latency | Khởi tạo |
| `spec-driven-development` | Cần chốt Mục 1.0, `DEFINE.md`, `DESIGN.md`, Section 1 `walkthrough.md`, baseline | Đặc tả |
| `constraint-driven-development` | Chưa có `CONSTRAINTS.md`, cần khóa ngưỡng chất lượng và chặn bỏ qua test/lint | Đặc tả |
| `planning-and-task-breakdown` | Cần phân rã spec thành task nguyên tử có thứ tự phụ thuộc và tiêu chí nghiệm thu | Kế hoạch |

### 2. Xây dựng, Kiểm thử & Chất lượng (Build, Verify & Quality)
| Skill | Kích hoạt khi | Giai đoạn |
|---|---|---|
| `source-driven-development` | Dùng PyTorch, Transformers, Scikit-learn, FastAPI, React... cần kiểm tra API chính thức | Xây dựng |
| `incremental-implementation` | Triển khai tính năng lớn nhiều file theo từng lát cắt dọc nhỏ có thể kiểm chứng | Xây dựng |
| `test-driven-development` | Viết unit/integration test, kiểm tra tensor shape, chống leakage, 1-batch sanity overfit | Kiểm thử |
| `doubt-driven-development` | Quyết định rủi ro cao hoặc metric cao bất thường so với baseline, cần kiểm toán đối kháng | Kiểm toán |
| `debugging-and-error-recovery` | Bug logic, test fail, build lỗi, CUDA OOM, loss NaN/Inf, gradient tiêu biến, lỗi Kaggle | Gỡ lỗi |
| `code-review-and-quality` | Review diff/PR theo 5 trục (Correctness, Readability, Architecture, Security, Performance) | Rà soát |
| `code-simplification` | Refactor notebook sang `src/`, bỏ biến toàn cục, dead code, tối giản cấu trúc | Rà soát |
| `performance-optimization` | N+1 query, bundle/latency chậm, GPU utilization thấp, VRAM căng, tối ưu DataLoader/AMP | Tối ưu |

### 3. Giao diện, Bảo mật & Vận hành Production (SWE, UI, Ops)
| Skill | Kích hoạt khi | Giai đoạn |
|---|---|---|
| `api-and-interface-design` | Thiết kế boundary module, REST/GraphQL/FastAPI inference API, Pydantic contract | Xây dựng |
| `frontend-ui-engineering` | Xây dựng UI web/Streamlit/React chuẩn design system, responsive, WCAG accessibility | Xây dựng |
| `browser-testing-with-devtools` | Kiểm thử UI thực tế trên trình duyệt qua Chrome DevTools (DOM, Console, Network, Trace) | Kiểm thử |
| `security-and-hardening` | Xử lý untrusted input, auth/authz, secret, SSRF, dependency audit, privacy, LLM output | Bảo mật |
| `observability-and-instrumentation` | Thiết kế structured logging, RED/USE metrics, OpenTelemetry tracing, alerts & runbooks | Vận hành |
| `ci-cd-and-automation` | Cấu hình CI quality gates (lint, typecheck, test, build, audit), deploy & rollback | Tự động hóa |
| `deprecation-and-migration` | Gỡ bỏ API/hệ thống cũ, chuyển đổi người dùng, DB schema migration (expand/contract) | Bảo trì |
| `shipping-and-launch` | Checklist trước khi release production, feature flag, staged canary rollout, rollback | Phát hành |

### 4. Dữ liệu, AI/DL, Tái lập & Thí nghiệm (DS/ML/DL)
| Skill | Kích hoạt khi | Giai đoạn |
|---|---|---|
| `environment-and-reproducibility` | Cố định seed, deterministic, suy ra `Requires-Python`, `environment_snapshot.json`, đồng bộ env | Xây dựng |
| `time-series-dl-pipeline` | Dự báo chuỗi thời gian: ADF/KPSS, ACF/PACF, chronological split, sliding window, multi-step | Chuyên ngành |
| `kaggle-remote-execution` | Chạy GPU trên Kaggle, `/kaggle/input` vs `/kaggle/working`, secrets, thu hồi notebook | Thực thi |
| `walkthrough-and-experiment-tracking` | Cập nhật Section 2 `walkthrough.md` sau mỗi run, ghi đủ metric và diễn giải ảnh output | Ghi vết |

### 5. Git, Artifacts & Tài liệu (Ship & Docs)
| Skill | Kích hoạt khi | Giai đoạn |
|---|---|---|
| `version-control-and-artifacts` | Branching, atomic commit, `.gitignore`, `outputs/runs/` vs `outputs/published/`, release tag | Quản lý Git |
| `documentation-and-adrs` | Tổng hợp Section 3 `walkthrough.md`, chẩn đoán lỗi/confusion matrix, Model Card, `docs/adr/` | Báo cáo |

---

## 2. Bảng Tra cứu theo Triệu chứng (Symptom -> Skill)

| Triệu chứng / Tình huống | Skill / Checklist cần gọi |
|---|---|
| "Muốn làm dự án nhưng chưa biết phạm vi / đề tài" | `idea-refine` -> `interview-me` |
| "Yêu cầu mơ hồ, chưa rõ user, metric hay ràng buộc" | `interview-me` -> `spec-driven-development` |
| "Agent tự ý skip test hoặc thêm `# noqa` / `@ts-ignore`" | `constraint-driven-development` |
| "Code quá nhiều file cùng lúc, dễ gãy" | `planning-and-task-breakdown` -> `incremental-implementation` |
| "Cần kiểm chứng API thư viện bản mới (PyTorch, HF, FastAPI...)" | `source-driven-development` |
| "Model không hội tụ sau nhiều epoch" | `test-driven-development` (1-batch sanity) -> `debugging-and-error-recovery` |
| "CUDA out of memory / Loss NaN / Bus error Kaggle" | `debugging-and-error-recovery` -> `performance-optimization` |
| "Metric cao bất thường ngay lần đầu (nghi leakage)" | `doubt-driven-development` |
| "Kết quả chạy 2 lần khác nhau" | `environment-and-reproducibility` |
| "Bài toán dự báo giá / cảm biến theo thời gian" | `time-series-dl-pipeline` + `docs/time_series.md` |
| "UI web/Streamlit vỡ layout, lỗi console hoặc a11y" | `frontend-ui-engineering` -> `browser-testing-with-devtools` |
| "Đóng gói model thành API / thêm xác thực đầu vào" | `api-and-interface-design` + `security-and-hardening` |
| "Đẩy code lên Kaggle chạy GPU và lấy artifact về" | Checklist `pre_remote_gpu.md` -> `kaggle-remote-execution` |
| "Code notebook lộn xộn, cần đưa vào `src/`" | `code-simplification` -> `code-review-and-quality` |
| "Cần ghi vết run mới và phân tích biểu đồ đầu ra" | `walkthrough-and-experiment-tracking` -> `documentation-and-adrs` |
| "Lỡ commit file nặng hoặc chuẩn bị publish `outputs/published/`" | `version-control-and-artifacts` + Checklist `pre_commit.md` |
| "Chuẩn bị phát hành / nộp bài cuối cùng" | Checklist `pre_release_or_submission.md` + `shipping-and-launch` |

---

## 3. Bảng Tra cứu theo Deliverable

| Artifact cần tạo / cập nhật | Skill chịu trách nhiệm |
|---|---|
| `DEFINE.md`, `DESIGN.md`, `walkthrough.md` Section 1 | `spec-driven-development` |
| `CONSTRAINTS.md` | `constraint-driven-development` |
| `plan-progress.status.md` | `planning-and-task-breakdown` |
| `src/` module sạch + `src/*/README.md` | `incremental-implementation` + `code-simplification` |
| `tests/` + 1-batch sanity overfit | `test-driven-development` |
| `environment_snapshot.json` + `requirements.txt` | `environment-and-reproducibility` |
| `walkthrough.md` Section 2 + bảng thí nghiệm | `walkthrough-and-experiment-tracking` |
| `walkthrough.md` Section 3 + Model Card + `docs/adr/` | `documentation-and-adrs` |
| `outputs/published/` + lịch sử Git sạch | `version-control-and-artifacts` |
| Inference API / Web UI / CI pipeline | `api-and-interface-design`, `frontend-ui-engineering`, `ci-cd-and-automation` |
