#!/usr/bin/env python3
from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path

from project_utils import ensure_empty_destination, remove_tree, render_tree


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="初始化企业 AI 客户项目目录")
    parser.add_argument("--output", required=True, type=Path, help="项目目录")
    parser.add_argument("--project-name", required=True, help="项目名称")
    parser.add_argument("--client", required=True, help="客户名称")
    parser.add_argument("--owner", default="Miles", help="项目负责人")
    parser.add_argument("--date", default=date.today().isoformat(), help="创建日期，YYYY-MM-DD")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    skill_root = Path(__file__).resolve().parents[1]
    source = skill_root / "assets" / "project-template" / "common"
    context = {
        "PROJECT_NAME": args.project_name,
        "CLIENT_NAME": args.client,
        "OWNER": args.owner,
        "CREATED_ON": args.date,
        "TRACK": "undecided",
    }
    destination_prepared = False
    try:
        ensure_empty_destination(args.output)
        destination_prepared = True
        render_tree(source, args.output, context)
        (args.output / "02-solution-design").mkdir(parents=True, exist_ok=True)
        (args.output / "99-evidence" / "raw").mkdir(parents=True, exist_ok=True)
        (args.output / "99-evidence" / "working").mkdir(parents=True, exist_ok=True)
    except Exception:
        if destination_prepared:
            remove_tree(args.output)
        raise
    print(f"已初始化项目：{args.output}")
    print("下一步：完成 01-discovery，并在立项后运行 add_delivery_track.py。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
