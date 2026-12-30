"""Offline regression tests for the Claude Code adapter, using an isolated home."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[1]


class ClaudeInstall(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="omnis test ")
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.dest = self.home / ".claude/skills/omnis"

    def run_script(self, path, *args, success=True):
        result = subprocess.run(
            [sys.executable, "-B", str(path), *map(str, args)],
            cwd=self.home, env=dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home)),
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode == 0, success, result.stdout + result.stderr)
        return result.stdout

    def install(self, *args, **kw):
        return self.run_script(SOURCE / "scripts/install.py", "--host", "claude-code", *args, **kw)

    def test_native_entry(self):
        self.install("--dry-run")
        self.assertFalse(self.dest.parent.exists())
        self.install()
        entry = (self.dest / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(entry.startswith("---\nname: omnis\n"))
        for token in ("argument-hint:", "user-invocable: true", "${CLAUDE_SKILL_DIR}", "$ARGUMENTS"):
            self.assertIn(token, entry)
        for token in ("allowed-tools:", "!`", "commands are text conventions"):
            self.assertNotIn(token, entry)
        for target in re.findall(r'\]\(([^)#]+)\)', entry):
            self.assertTrue((self.dest / target).is_file(), target)
        scripts = self.dest / "scripts"
        self.assertEqual(json.loads(self.run_script(scripts / "validate.py"))["status"], "PASS")
        self.assertEqual(len(json.loads(self.run_script(scripts / "route.py", "--list"))), 10)
        plan = json.loads(self.run_script(scripts / "route.py", "--plan", "--", "Build a dashboard for AI agents"))
        self.assertEqual(plan["route"], "atelier")
        self.assertEqual(plan["modules"], ["frontend", "motion", "quality"])
        result = json.loads(self.run_script(scripts / "catalog.py", "--curated", "--query", "three.js", "--limit", 5))
        self.assertGreater(result["matched"], 0)

    def test_upgrade_preserves_neighbors(self):
        self.install()
        other = self.dest.parent / "other"
        other.mkdir()
        (other / "SKILL.md").write_text("keep")
        (self.dest / "local.md").write_text("custom")
        self.install(success=False)
        self.assertEqual((self.dest / "local.md").read_text(), "custom")
        self.install("--replace")
        backups = list((self.home / ".claude/omnis-backups").glob("*/omnis/local.md"))
        self.assertEqual([item.read_text() for item in backups], ["custom"])
        self.assertEqual((other / "SKILL.md").read_text(), "keep")

    def test_project_and_other_hosts(self):
        base = self.home / "a project/.claude/skills"
        self.install("--target", base)
        self.assertIn("$ARGUMENTS", (base / "omnis/SKILL.md").read_text(encoding="utf-8"))
        self.assertFalse(self.dest.exists())
        for host in ("codex", "grok"):
            self.run_script(SOURCE / "scripts/install.py", "--host", host, "--target", self.home / host)
            self.assertEqual((self.home / host / "omnis/SKILL.md").read_bytes(), (SOURCE / "SKILL.md").read_bytes())


if __name__ == "__main__":
    unittest.main()
