#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from project_utils import TRACKS, read_frontmatter


COMMON_REQUIRED = {
    "discovery": [
        "00-project-control/project-profile.md",
        "00-project-control/delivery-register.md",
        "00-project-control/stakeholder-raci.md",
        "00-project-control/risk-issue-decision-log.md",
        "01-discovery/interview-plan.md",
        "01-discovery/current-state.md",
        "01-discovery/opportunity-scorecard.md",
        "01-discovery/first-project-decision.md",
        "99-evidence/source-register.md",
    ],
    "design": [
        "00-project-control/statement-of-work.md",
        "00-project-control/data-access-register.md",
        "00-project-control/change-register.md",
    ],
    "pilot": [
        "03-pilot-and-validation/test-plan.md",
        "03-pilot-and-validation/run-log.md",
    ],
    "handover": [
        "03-pilot-and-validation/acceptance-report.md",
        "04-handover/operating-guide.md",
        "04-handover/training-and-handover.md",
        "04-handover/final-report.md",
    ],
}

TRACK_REQUIRED = {
    "rag": [
        "02-solution-design/knowledge-scope.md",
        "02-solution-design/source-and-ingestion-design.md",
        "02-solution-design/retrieval-and-evaluation-design.md",
        "02-solution-design/knowledge-governance.md",
    ],
    "agent": [
        "02-solution-design/workflow-contract.md",
        "02-solution-design/agent-law-and-permissions.md",
        "02-solution-design/runtime-and-recovery.md",
        "02-solution-design/validation-ladder.md",
    ],
    "geo": [
        "02-solution-design/prompt-universe.md",
        "02-solution-design/evidence-register.md",
        "02-solution-design/baseline-and-experiment.md",
        "02-solution-design/geo-governance.md",
    ],
}

STAGES = ["discovery", "design", "pilot", "handover"]
UNRESOLVED = re.compile(r"\{\{[A-Z_]+\}\}|\[(?:待填写|待确认|待补充)\]")


def required_files(stage: str, track: str) -> list[str]:
    index = STAGES.index(stage)
    result: list[str] = []
    for current in STAGES[: index + 1]:
        result.extend(COMMON_REQUIRED[current])
    if index >= STAGES.index("design") and track in TRACK_REQUIRED:
        result.extend(TRACK_REQUIRED[track])
    return result


def validate(project_dir: Path, stage: str) -> dict[str, object]:
    errors: list[dict[str, str]] = []
    profile = project_dir / "00-project-control" / "project-profile.md"
    metadata: dict[str, str] = {}
    if profile.exists():
        try:
            metadata = read_frontmatter(profile)
        except ValueError as exc:
            errors.append({"code": "invalid_profile", "file": str(profile), "message": str(exc)})
    else:
        errors.append({"code": "missing_profile", "file": str(profile), "message": "缺少项目档案"})
    track = metadata.get("track", "undecided")
    if STAGES.index(stage) >= STAGES.index("design") and track not in TRACKS:
        errors.append({"code": "missing_track", "file": str(profile), "message": "方案阶段前必须挂载 rag、agent 或 geo 轨道"})

    checked: list[str] = []
    for relative in required_files(stage, track):
        path = project_dir / relative
        checked.append(relative)
        if not path.exists():
            errors.append({"code": "missing_file", "file": relative, "message": "缺少阶段必需文件"})
            continue
        content = path.read_text(encoding="utf-8")
        if not content.startswith("#") and not content.startswith("---"):
            errors.append({"code": "invalid_markdown", "file": relative, "message": "文件缺少标题或 frontmatter"})
        if UNRESOLVED.search(content):
            errors.append({"code": "unresolved_placeholder", "file": relative, "message": "仍有未完成占位符"})

    return {
        "ok": not errors,
        "stage": stage,
        "track": track,
        "checked_files": checked,
        "errors": errors,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="检查企业 AI 项目阶段交付完整性")
    parser.add_argument("--project-dir", required=True, type=Path)
    parser.add_argument("--stage", required=True, choices=STAGES)
    parser.add_argument("--json", action="store_true", dest="as_json")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    result = validate(args.project_dir, args.stage)
    if args.as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    elif result["ok"]:
        print(f"通过：{args.stage} 阶段，共检查 {len(result['checked_files'])} 个文件。")
    else:
        print(f"未通过：{args.stage} 阶段发现 {len(result['errors'])} 个问题。")
        for error in result["errors"]:
            print(f"- [{error['code']}] {error['file']}: {error['message']}")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
