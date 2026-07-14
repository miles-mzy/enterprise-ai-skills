from __future__ import annotations

import re
import shutil
from pathlib import Path


TRACKS = {"rag", "agent", "geo"}
TOKEN_PATTERN = re.compile(r"\{\{([A-Z_]+)\}\}")


def ensure_empty_destination(destination: Path) -> None:
    if destination.exists() and any(destination.iterdir()):
        raise ValueError(f"目标目录不是空目录：{destination}")
    destination.mkdir(parents=True, exist_ok=True)


def render_tree(source: Path, destination: Path, context: dict[str, str]) -> None:
    for item in sorted(source.rglob("*")):
        relative = item.relative_to(source)
        target = destination / relative
        if item.is_dir():
            target.mkdir(parents=True, exist_ok=True)
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        content = item.read_text(encoding="utf-8")
        rendered = TOKEN_PATTERN.sub(lambda match: context.get(match.group(1), match.group(0)), content)
        target.write_text(rendered, encoding="utf-8")


def read_frontmatter(path: Path) -> dict[str, str]:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---":
        raise ValueError(f"缺少 Markdown frontmatter：{path}")
    result: dict[str, str] = {}
    for line in lines[1:]:
        if line == "---":
            return result
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        result[key.strip()] = value.strip()
    raise ValueError(f"frontmatter 没有结束标记：{path}")


def update_frontmatter(path: Path, updates: dict[str, str]) -> None:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---":
        raise ValueError(f"缺少 Markdown frontmatter：{path}")
    seen: set[str] = set()
    end = None
    for index in range(1, len(lines)):
        if lines[index] == "---":
            end = index
            break
        if ":" not in lines[index]:
            continue
        key = lines[index].split(":", 1)[0].strip()
        if key in updates:
            lines[index] = f"{key}: {updates[key]}"
            seen.add(key)
    if end is None:
        raise ValueError(f"frontmatter 没有结束标记：{path}")
    for key, value in updates.items():
        if key not in seen:
            lines.insert(end, f"{key}: {value}")
            end += 1
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def copy_track_assets(skill_root: Path, project_dir: Path, track: str, context: dict[str, str]) -> None:
    if track not in TRACKS:
        raise ValueError(f"不支持的专业轨道：{track}")
    source = skill_root / "assets" / "project-template" / "tracks" / track
    destination = project_dir / "02-solution-design"
    if any(destination.iterdir()):
        raise ValueError("02-solution-design 已有文件，请先处理现有方案，不能静默覆盖")
    temporary = project_dir / f".track-{track}.tmp"
    if temporary.exists():
        raise ValueError(f"发现未清理的轨道临时目录：{temporary}")
    temporary.mkdir()
    try:
        render_tree(source, temporary, context)
        for item in sorted(temporary.iterdir()):
            item.replace(destination / item.name)
    finally:
        remove_tree(temporary)


def remove_tree(path: Path) -> None:
    if path.exists():
        shutil.rmtree(path)
