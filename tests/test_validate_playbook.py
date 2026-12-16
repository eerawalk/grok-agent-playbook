"""Offline tests for scripts/validate_playbook.py (stdlib unittest)."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate_playbook as vp  # noqa: E402


def write(root: Path, name: str, text: str) -> None:
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


class MarkdownChecks(unittest.TestCase):
    def test_broken_relative_link_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(root, "README.md", "[gone](docs/missing.md)\n")
            problems, _, _ = vp.check_markdown(root)
            self.assertEqual(len(problems), 1)
            self.assertIn("broken relative link", problems[0])

    def test_external_and_anchor_links_are_skipped(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(
                root,
                "README.md",
                "[web](https://example.com) [top](#top) [mail](mailto:a@b.c)\n",
            )
            problems, _, links = vp.check_markdown(root)
            self.assertEqual(problems, [])
            self.assertEqual(links, 0)

    def test_unbalanced_fence_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(root, "README.md", "```bash\necho hi\n")
            problems, _, _ = vp.check_markdown(root)
            self.assertTrue(any("unbalanced" in p for p in problems))


class JsonChecks(unittest.TestCase):
    def test_invalid_json_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(root, "examples/bad.json", "{not json")
            problems, _ = vp.check_json(root)
            self.assertTrue(any("invalid JSON" in p for p in problems))

    def test_mcp_env_must_be_a_placeholder(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(
                root,
                "examples/mcp-servers.example.json",
                '{"mcpServers": {"x": {"command": "run",'
                ' "env": {"API_KEY": "real-looking-value"}}}}',
            )
            problems, _ = vp.check_json(root)
            self.assertTrue(any("placeholder" in p for p in problems))


class SecretChecks(unittest.TestCase):
    def test_token_shape_is_reported_without_echoing_it(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            fake = "github_pat_" + "A" * 30
            write(root, "notes.md", f"token: {fake}\n")
            problems = vp.check_secrets(root)
            self.assertEqual(len(problems), 1)
            self.assertNotIn(fake, problems[0])


class RepositoryItself(unittest.TestCase):
    def test_this_repository_validates_clean(self):
        problems, stats = vp.validate(ROOT)
        self.assertEqual(problems, [])
        self.assertGreater(stats["relative_links"], 0)


if __name__ == "__main__":
    unittest.main()
