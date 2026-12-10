"""Integrity audit tests for Project-Skeleton (.agents skills, templates, and clean text)."""

from pathlib import Path
import re

import yaml

ROOT = Path(__file__).resolve().parent.parent

EXPECTED_29_SKILLS = {
    "using-skills",
    "context-engineering",
    "interview-me",
    "idea-refine",
    "spec-driven-development",
    "constraint-driven-development",
    "planning-and-task-breakdown",
    "source-driven-development",
    "incremental-implementation",
    "test-driven-development",
    "doubt-driven-development",
    "debugging-and-error-recovery",
    "code-review-and-quality",
    "code-simplification",
    "performance-optimization",
    "api-and-interface-design",
    "frontend-ui-engineering",
    "browser-testing-with-devtools",
    "security-and-hardening",
    "observability-and-instrumentation",
    "ci-cd-and-automation",
    "deprecation-and-migration",
    "shipping-and-launch",
    "environment-and-reproducibility",
    "time-series-dl-pipeline",
    "kaggle-remote-execution",
    "walkthrough-and-experiment-tracking",
    "version-control-and-artifacts",
    "documentation-and-adrs",
}

REQUIRED_SKILL_SECTIONS = [
    "## 1. Tổng quan",
    "## 2. Khi nào kích hoạt (Triggers)",
    "## 3. Hợp đồng Input / Output",
    "## 4. Quy trình chi tiết",
    "## 5. Deliverables",
    "## 6. Bàn giao (Handoff)",
    "## 7. Chế độ thất bại thường gặp (Failure Modes)",
    "## 8. Definition of Done",
    "## 9. Chống biện minh (Anti-Rationalization)",
]


def test_all_29_skills_exist_and_follow_9_section_standard() -> None:
    skills_dir = ROOT / ".agents" / "skills"
    found_dirs = {p.name for p in skills_dir.iterdir() if p.is_dir()}
    assert found_dirs == EXPECTED_29_SKILLS

    index_text = (skills_dir / "INDEX.md").read_text(encoding="utf-8")
    for skill_name in sorted(EXPECTED_29_SKILLS):
        assert f"`{skill_name}`" in index_text, f"{skill_name} missing from INDEX.md"
        skill_file = skills_dir / skill_name / "SKILL.md"
        assert skill_file.exists(), f"Missing {skill_file}"

        text = skill_file.read_text(encoding="utf-8")
        assert text.startswith("---\n"), f"{skill_name} missing YAML frontmatter"
        parts = text.split("---\n", 2)
        meta = yaml.safe_load(parts[1])
        assert meta["name"] == skill_name
        assert isinstance(meta["description"], str) and len(meta["description"]) > 15
        assert "```" not in text, f"{skill_name} must not embed fenced code blocks"

        last_pos = -1
        for heading in REQUIRED_SKILL_SECTIONS:
            pos = text.find(heading)
            assert pos > last_pos, f"{skill_name} missing or out-of-order section: {heading}"
            last_pos = pos


def test_checklists_templates_and_docs_exist() -> None:
    checklists = {"project_bootstrap.md", "pre_commit.md", "pre_remote_gpu.md", "pre_release_or_submission.md"}
    assert checklists == {p.name for p in (ROOT / ".agents" / "checklists").glob("*.md")}

    required_templates = {
        "SKILL_TEMPLATE.md",
        "walkthrough_template.md",
        "description_brief_template.md",
        "define_template.md",
        "design_template.md",
        "constraints_template.md",
        "plan_progress_template.md",
        "project_readme_template.md",
        "submodule_readme_template.md",
        "slide_define_design_template.md",
        "DESIGN_TOKENS_template.md",
        "generate_html_report_template.py",
        "gitignore_template",
        "requirements_template.txt",
        "ci_workflow_template.yml",
    }
    found_tpl = {p.name for p in (ROOT / ".agents" / "templates").iterdir() if p.is_file()}
    assert required_templates.issubset(found_tpl)

    required_docs = {"eda.md", "eda-image.md", "feature.md", "feature-image.md", "time_series.md", "dl_flow.md", "dl_data.md", "dl_training.md"}
    assert required_docs.issubset({p.name for p in (ROOT / "docs").glob("*.md")})


def test_zero_emoji_policy_across_code_and_governance() -> None:
    emoji_pattern = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]")
    for folder in ("labs", "tests", ".agents"):
        for path in (ROOT / folder).rglob("*"):
            if not path.is_file() or path.suffix.lower() not in {".py", ".md", ".yaml", ".yml", ".json", ".txt"}:
                continue
            content = path.read_text(encoding="utf-8")
            assert not emoji_pattern.search(content), f"Emoji/symbol found in {path}"
