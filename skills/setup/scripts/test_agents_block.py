"""Tests for agents_block.py: the block survives a rewrite with the project's
section intact, and a hand edit inside the block is caught."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import agents_block  # noqa: E402


class AgentsBlock(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.block = Path(self.dir.name) / "block.md"
        self.block.write_text("# Rules\n\n1. Be careful.\n", encoding="utf-8")
        self.agents = Path(self.dir.name) / "AGENTS.md"

    def tearDown(self):
        self.dir.cleanup()

    def test_a_fresh_block_checks_clean(self):
        agents_block.write(self.block, self.agents, "1.0.0")
        self.assertEqual(agents_block.check(self.agents), 0)

    def test_rewriting_keeps_the_project_section(self):
        agents_block.write(self.block, self.agents, "1.0.0")
        text = self.agents.read_text().replace("<!-- Filled in by setup. -->", "Docs language: pt-BR")
        self.agents.write_text(text)
        self.block.write_text("# Rules\n\n1. Be careful.\n2. Be kind.\n")
        agents_block.write(self.block, self.agents, "1.1.0")
        out = self.agents.read_text()
        self.assertIn("Docs language: pt-BR", out)
        self.assertIn("2. Be kind.", out)
        self.assertEqual(out.count("keel:agents:start"), 1)
        self.assertEqual(agents_block.check(self.agents), 0)

    def test_an_edit_inside_the_block_is_caught(self):
        agents_block.write(self.block, self.agents, "1.0.0")
        self.agents.write_text(self.agents.read_text().replace("Be careful", "Be reckless"))
        self.assertEqual(agents_block.check(self.agents), 1)

    def test_an_existing_agents_file_without_a_block_keeps_its_text_after_it(self):
        self.agents.write_text("# Old notes\n\nKeep me.\n")
        agents_block.write(self.block, self.agents, "1.0.0")
        out = self.agents.read_text()
        self.assertLess(out.index("keel:agents:end"), out.index("Keep me."))
        self.assertEqual(agents_block.check(self.agents), 0)

    def test_ci_shell_digest_matches_the_recorded_digest(self):
        agents_block.write(self.block, self.agents, "1.0.0")
        if not shutil_which("awk") or not shutil_which("sha256sum"):
            self.skipTest("awk or sha256sum not available")
        cmd = "awk '/<!-- keel:agents:start/{f=1;next} /<!-- keel:agents:end -->/{f=0} f' AGENTS.md | sha256sum"
        digest = subprocess.run(cmd, shell=True, cwd=self.dir.name, capture_output=True, text=True).stdout.split()[0]
        self.assertIn(f"sha256={digest}", self.agents.read_text())


def shutil_which(name):
    from shutil import which
    return which(name)


if __name__ == "__main__":
    unittest.main()
