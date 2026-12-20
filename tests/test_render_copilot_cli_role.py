import unittest

from scripts.render_role import render_copilot_cli_role


class CopilotCliRoleRendererTests(unittest.TestCase):
    def role(self):
        return {
            "id": "code-reviewer",
            "name": "Code reviewer",
            "purpose": "Inspect changes for correctness and maintainability.",
            "activate_when": ["A non-trivial patch is ready"],
            "inputs": ["Diff", "Acceptance criteria"],
            "outputs": ["Prioritized findings"],
            "constraints": ["Review the actual diff."],
        }

    def test_renders_copilot_cli_strict_tool_profile(self):
        rendered = render_copilot_cli_role(
            self.role(),
            ["read", "search", "github/get_file_contents"],
            ["read", "search", "edit", "github/get_file_contents"],
        )
        self.assertIn("target: github-copilot", rendered)
        self.assertIn("strict-tools-list: true", rendered)
        self.assertIn('  - "read"', rendered)
        self.assertIn('  - "github/get_file_contents"', rendered)
        self.assertNotIn('  - "edit"', rendered)
        self.assertIn("not an OS sandbox", rendered)

    def test_rejects_empty_or_unobserved_tool_grants(self):
        with self.assertRaisesRegex(ValueError, "explicit --allow-tool"):
            render_copilot_cli_role(self.role(), [], ["read"])
        with self.assertRaisesRegex(ValueError, "not observed"):
            render_copilot_cli_role(self.role(), ["edit"], ["read"])

    def test_rejects_wildcards_and_malformed_tool_names(self):
        with self.assertRaisesRegex(ValueError, "aliases or namespaced"):
            render_copilot_cli_role(self.role(), ["*"], ["*"])
        with self.assertRaisesRegex(ValueError, "aliases or namespaced"):
            render_copilot_cli_role(self.role(), ["github/*"], ["github/*"])

    def test_rejects_duplicate_tools(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            render_copilot_cli_role(self.role(), ["read", "read"], ["read"])


if __name__ == "__main__":
    unittest.main()
