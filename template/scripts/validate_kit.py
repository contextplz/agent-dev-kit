#!/usr/bin/env python3
"""Structural validator for the Production AI Agent Engineering Kit.

Run from repository root:
  python template/scripts/validate_kit.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = ROOT / "skill" / "production-ai-agent-engineering"
TEMPLATE_DIR = ROOT / "template"
SKILL_MD = SKILL_DIR / "SKILL.md"
REF_MAP = SKILL_DIR / "REFERENCE_MAP.md"

MAX_SKILL_LINES = 500

REQUIRED_SKILL_FILES = [
    "SKILL.md",
    "BUILD_WORKFLOW.md",
    "DECISION_GUIDE.md",
    "QUALITY_GATES.md",
    "ANTI_PATTERNS.md",
    "REFERENCE_MAP.md",
]

REQUIRED_TEMPLATE_FILES = [
    "README.md",
    "SOURCES.md",
    "product/problem-brief.md",
    "product/risk-classification.md",
    "product/user-journeys.md",
    "architecture/system-overview.md",
    "architecture/patterns.md",
    "architecture/trust-boundaries.md",
    "architecture/deployment.md",
    "architecture/multi-agent.md",
    "contracts/agent-loop.md",
    "contracts/model-gateway.md",
    "contracts/prompts-and-outputs.md",
    "contracts/context-pipeline.md",
    "contracts/memory.md",
    "contracts/state.md",
    "contracts/tools.md",
    "contracts/approvals.md",
    "contracts/api-and-events.md",
    "contracts/interop.md",
    "contracts/observability.md",
    "security/threat-model.md",
    "security/controls-checklist.md",
    "security/prompt-injection.md",
    "security/mcp-and-tools.md",
    "security/governance.md",
    "evaluation/strategy.md",
    "evaluation/rubric.md",
    "evaluation/eval-case-schema.md",
    "evaluation/adversarial.md",
    "operations/runbook.md",
    "operations/slos-alerts.md",
    "operations/incident-response.md",
    "operations/cost-and-capacity.md",
    "operations/deployment-rollback.md",
    "edge-cases/failure-modes.md",
    "edge-cases/reliability.md",
    "edge-cases/context-and-memory.md",
    "checklists/mvp.md",
    "checklists/reliability.md",
    "checklists/security.md",
    "checklists/observability.md",
    "checklists/production-readiness.md",
    "adr/ADR-000-template.md",
    "adr/ADR-001-orchestration-style.md",
    "adr/ADR-002-memory-store.md",
    "adr/ADR-003-model-routing.md",
    "artifacts/agent-manifest.md",
    "artifacts/tool-manifest.md",
    "artifacts/data-inventory.md",
    "artifacts/risk-register.md",
    "artifacts/eval-plan.md",
    "artifacts/launch-approval.md",
    "artifacts/incident-report.md",
    "artifacts/change-log.md",
    "scripts/validate_kit.py",
]

# Accidental hard lock-in in normative template docs (ADRs may discuss options).
LOCKIN_PATTERNS = [
    re.compile(r"from\s+langgraph", re.I),
    re.compile(r"import\s+langgraph", re.I),
    re.compile(r"openai\.agents", re.I),
    re.compile(r"from\s+agents\s+import", re.I),
    re.compile(r"CrewAI", re.I),
]

LOCKIN_ALLOW_DIRS = {"adr", "scripts"}
LOCKIN_ALLOW_FILES = {"SOURCES.md", "README.md"}

MD_LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


class Result:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def err(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)


def check_exists(res: Result) -> None:
    if not SKILL_DIR.is_dir():
        res.err(f"Missing skill dir: {SKILL_DIR}")
    if not TEMPLATE_DIR.is_dir():
        res.err(f"Missing template dir: {TEMPLATE_DIR}")
    for name in REQUIRED_SKILL_FILES:
        p = SKILL_DIR / name
        if not p.is_file():
            res.err(f"Missing skill file: {p.relative_to(ROOT)}")
    for rel in REQUIRED_TEMPLATE_FILES:
        p = TEMPLATE_DIR / rel
        if not p.is_file():
            res.err(f"Missing template file: template/{rel}")


def check_skill_frontmatter(res: Result) -> None:
    if not SKILL_MD.is_file():
        return
    text = SKILL_MD.read_text(encoding="utf-8")
    if not text.startswith("---"):
        res.err("SKILL.md missing YAML frontmatter")
        return
    end = text.find("\n---", 3)
    if end == -1:
        res.err("SKILL.md frontmatter not closed")
        return
    fm = text[3:end]
    if not re.search(r"^name:\s*\S+", fm, re.M):
        res.err("SKILL.md frontmatter missing name")
    if not re.search(r"^description:\s*", fm, re.M):
        res.err("SKILL.md frontmatter missing description")
    lines = text.splitlines()
    if len(lines) > MAX_SKILL_LINES:
        res.err(f"SKILL.md has {len(lines)} lines (max {MAX_SKILL_LINES})")


def check_skill_links(res: Result) -> None:
    """SKILL.md links must be one-level deep within the skill directory."""
    if not SKILL_MD.is_file():
        return
    text = SKILL_MD.read_text(encoding="utf-8")
    for _label, target in MD_LINK.findall(text):
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        if target.startswith("#"):
            continue
        path = (SKILL_MD.parent / target.split("#")[0]).resolve()
        try:
            path.relative_to(SKILL_DIR.resolve())
        except ValueError:
            res.err(f"SKILL.md link escapes skill dir: {target}")
            continue
        if not path.is_file():
            res.err(f"SKILL.md broken link: {target}")


def paths_from_reference_map() -> set[str]:
    if not REF_MAP.is_file():
        return set()
    text = REF_MAP.read_text(encoding="utf-8")
    found: set[str] = set()
    for match in re.finditer(r"`(template/[^`]+)`", text):
        found.add(match.group(1))
    # Also accept bare paths in tables without always using template/ prefix
    for match in re.finditer(r"`((?:product|architecture|contracts|security|evaluation|"
                             r"operations|edge-cases|checklists|artifacts|adr|scripts)/[^`]+)`",
                             text):
        found.add("template/" + match.group(1))
    return found


def check_reference_map(res: Result) -> None:
    refs = paths_from_reference_map()
    if not refs:
        res.err("REFERENCE_MAP.md has no template path references")
        return
    for ref in sorted(refs):
        # Skip non-files (directories mentioned loosely)
        if ref.endswith("/"):
            continue
        p = ROOT / ref
        if not p.exists():
            res.err(f"REFERENCE_MAP path missing: {ref}")


def check_template_reachability(res: Result) -> None:
    """Every required template md should be referenced from README or REFERENCE_MAP."""
    readme = (TEMPLATE_DIR / "README.md").read_text(encoding="utf-8") if (TEMPLATE_DIR / "README.md").is_file() else ""
    ref_text = REF_MAP.read_text(encoding="utf-8") if REF_MAP.is_file() else ""
    blob = readme + "\n" + ref_text
    for rel in REQUIRED_TEMPLATE_FILES:
        if rel.endswith("validate_kit.py"):
            continue
        token = rel.replace("\\", "/")
        short = token.split("/")[-1]
        if token not in blob and f"`{token}`" not in blob and short not in blob and f"template/{token}" not in blob:
            # directory mention may suffice for scripts
            folder = token.split("/")[0]
            if folder not in blob and f"{folder}/" not in blob:
                res.warn(f"template/{token} not clearly referenced from README or REFERENCE_MAP")


def check_lockin(res: Result) -> None:
    for path in TEMPLATE_DIR.rglob("*.md"):
        rel = path.relative_to(TEMPLATE_DIR)
        if rel.parts[0] in LOCKIN_ALLOW_DIRS:
            continue
        if rel.name in LOCKIN_ALLOW_FILES:
            continue
        text = path.read_text(encoding="utf-8")
        for pat in LOCKIN_PATTERNS:
            if pat.search(text):
                res.err(f"Framework lock-in marker in template/{rel.as_posix()}: {pat.pattern}")


def count_todos(res: Result) -> None:
    count = 0
    for path in TEMPLATE_DIR.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        count += len(re.findall(r"TODO\(AGENT\)", text))
    res.warn(f"Found {count} TODO(AGENT) placeholders in template (expected for fillable kit)")


def main() -> int:
    res = Result()
    check_exists(res)
    check_skill_frontmatter(res)
    check_skill_links(res)
    check_reference_map(res)
    check_template_reachability(res)
    check_lockin(res)
    count_todos(res)

    for w in res.warnings:
        print(f"WARN: {w}")
    for e in res.errors:
        print(f"ERROR: {e}")

    if res.errors:
        print(f"\nFAILED with {len(res.errors)} error(s), {len(res.warnings)} warning(s)")
        return 1
    print(f"\nPASSED with {len(res.warnings)} warning(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
