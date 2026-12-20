import tempfile
import unittest
from pathlib import Path

from scripts.render_role import load_role, render_claude_role, write_output


class ClaudeRoleRendererTests(unittest.TestCase):
    def role(self):
        return {
            "id": "code-reviewer",
            "name": "Code reviewer",
            "purpose": "Inspect changes for correctness and maintainability.",
            "activate_when": ["A non-trivial patch is ready"],
            "inputs": ["Diff", "Acceptance criteria"],
            "outputs": ["Prioritized findings"],
            "constraints": ["Review the actual diff.", "Do not approve based on green CI alone."],
        }

    def test_renders_explicit_allowlist_and_role_contract(self):
        rendered = render_claude_role(self.role(), ["Read", "Grep"], ["Read", "Grep", "Bash"])
        self.assertIn('name: "code-reviewer"', rendered)
        self.assertIn('description: "Code reviewer: Inspect changes for correctness and maintainability."', rendered)
        self.assertIn('  - "Read"', rendered)
        self.assertIn('  - "Grep"', rendered)
        self.assertNotIn('  - "Bash"', rendered)
        self.assertIn("host permission rules or sandboxing", rendered)

    def test_rejects_empty_allowlist(self):
        with self.assertRaisesRegex(ValueError, "explicit --allow-tool"):
            render_claude_role(self.role(), [], ["Read"])

    def test_rejects_tool_not_in_observed_inventory(self):
        with self.assertRaisesRegex(ValueError, "not observed"):
            render_claude_role(self.role(), ["Bash"], ["Read"])

    def test_rejects_duplicate_and_malformed_tool_names(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            render_claude_role(self.role(), ["Read", "Read"], ["Read"])
        with self.assertRaisesRegex(ValueError, "tool names"):
            render_claude_role(self.role(), ["Read;Bash"], ["Read;Bash"])

    def test_output_refuses_to_overwrite_existing_file(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "role.md"
            target.write_text("existing", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "refusing to overwrite"):
                write_output(target, "replacement")
            self.assertEqual(target.read_text(encoding="utf-8"), "existing")

    def test_output_creates_parent_only_for_explicit_path(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "drafts" / "role.md"
            write_output(target, "draft")
            self.assertEqual(target.read_text(encoding="utf-8"), "draft")

    def test_loads_a_real_portable_role(self):
        role = load_role("code-reviewer")
        self.assertEqual(role["id"], "code-reviewer")
        self.assertTrue(role["constraints"])


if __name__ == "__main__":
    unittest.main()
