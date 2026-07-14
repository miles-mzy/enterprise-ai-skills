from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = SKILL_ROOT / "scripts"


class DeliveryScriptTests(unittest.TestCase):
    def run_script(self, script: str, *args: str, expect: int = 0) -> subprocess.CompletedProcess[str]:
        result = subprocess.run(
            [sys.executable, str(SCRIPTS / script), *args],
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, expect, result.stdout + result.stderr)
        return result

    def initialize(self, root: Path) -> Path:
        project = root / "project"
        self.run_script(
            "init_engagement.py",
            "--output",
            str(project),
            "--project-name",
            "知识系统试点",
            "--client",
            "示例客户",
        )
        return project

    def test_initialize_and_refuse_overwrite(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            project = self.initialize(Path(temp))
            self.assertTrue((project / "01-discovery" / "first-project-decision.md").exists())
            self.run_script(
                "init_engagement.py",
                "--output",
                str(project),
                "--project-name",
                "重复项目",
                "--client",
                "示例客户",
                expect=1,
            )

    def test_add_track_and_validate_placeholders(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            project = self.initialize(Path(temp))
            self.run_script("add_delivery_track.py", "--project-dir", str(project), "--track", "rag")
            profile = (project / "00-project-control" / "project-profile.md").read_text(encoding="utf-8")
            self.assertIn("track: rag", profile)
            result = self.run_script(
                "validate_engagement.py",
                "--project-dir",
                str(project),
                "--stage",
                "design",
                expect=1,
            )
            self.assertIn("unresolved_placeholder", result.stdout)

    def test_all_tracks_generate_and_reject_second_track(self) -> None:
        expected = {
            "rag": "knowledge-scope.md",
            "agent": "workflow-contract.md",
            "geo": "prompt-universe.md",
        }
        for track, required_file in expected.items():
            with self.subTest(track=track), tempfile.TemporaryDirectory() as temp:
                project = self.initialize(Path(temp))
                self.run_script("add_delivery_track.py", "--project-dir", str(project), "--track", track)
                self.assertTrue((project / "02-solution-design" / required_file).exists())
                self.run_script(
                    "add_delivery_track.py",
                    "--project-dir",
                    str(project),
                    "--track",
                    track,
                    expect=1,
                )

    def test_completed_design_passes(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            project = self.initialize(Path(temp))
            self.run_script("add_delivery_track.py", "--project-dir", str(project), "--track", "geo")
            for path in project.rglob("*.md"):
                content = path.read_text(encoding="utf-8").replace("[待填写]", "已确认")
                path.write_text(content, encoding="utf-8")
            self.run_script(
                "validate_engagement.py",
                "--project-dir",
                str(project),
                "--stage",
                "design",
            )

    def test_every_track_passes_handover_when_completed(self) -> None:
        for track in ("rag", "agent", "geo"):
            with self.subTest(track=track), tempfile.TemporaryDirectory() as temp:
                project = self.initialize(Path(temp))
                self.run_script("add_delivery_track.py", "--project-dir", str(project), "--track", track)
                for path in project.rglob("*.md"):
                    content = path.read_text(encoding="utf-8").replace("[待填写]", "已确认")
                    path.write_text(content, encoding="utf-8")
                self.run_script(
                    "validate_engagement.py",
                    "--project-dir",
                    str(project),
                    "--stage",
                    "handover",
                )


if __name__ == "__main__":
    unittest.main()
