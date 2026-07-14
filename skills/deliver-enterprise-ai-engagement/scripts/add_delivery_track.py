#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path

from project_utils import TRACKS, copy_track_assets, read_frontmatter, update_frontmatter


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="向企业 AI 项目挂载专业交付轨道")
    parser.add_argument("--project-dir", required=True, type=Path)
    parser.add_argument("--track", required=True, choices=sorted(TRACKS))
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    profile = args.project_dir / "00-project-control" / "project-profile.md"
    if not profile.exists():
        raise SystemExit(f"找不到项目档案：{profile}")
    metadata = read_frontmatter(profile)
    current = metadata.get("track", "undecided")
    if current != "undecided":
        raise SystemExit(f"项目已经挂载 {current} 轨道；新增轨道必须走正式变更或独立项目")
    context = {
        "PROJECT_NAME": metadata.get("project_name", ""),
        "CLIENT_NAME": metadata.get("client_name", ""),
        "OWNER": metadata.get("owner", "Miles"),
        "CREATED_ON": metadata.get("created_on", ""),
        "TRACK": args.track,
    }
    skill_root = Path(__file__).resolve().parents[1]
    copy_track_assets(skill_root, args.project_dir, args.track, context)
    update_frontmatter(profile, {"track": args.track, "status": "design"})
    print(f"已挂载专业轨道：{args.track}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
