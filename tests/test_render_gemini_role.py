import unittest

from scripts.render_role import render_gemini_role


class GeminiRoleRendererTests(unittest.TestCase):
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

    def test_renders_local_subagent_with_explicit_tools(self):
        rendered = render_gemini_role(
            self.role(),
            ["read_file", "grep_search"],
            ["read_file", "grep_search", "run_shell_command"],
        )
        self.assertIn('name: "code-reviewer"', rendered)
        self.assertIn("kind: local", rendered)
        self.assertIn('  - "read_file"', rendered)
        self.assertIn('  - "grep_search"', rendered)
        self.assertNotIn("run_shell_command", rendered)
        self.assertNotIn("mcpServers:", rendered)

    def test_rejects_empty_or_unobserved_tool_grants(self):
        with self.assertRaisesRegex(ValueError, "explicit --allow-tool"):
            render_gemini_role(self.role(), [], ["read_file"])
        with self.assertRaisesRegex(ValueError, "not observed"):
            render_gemini_role(self.role(), ["run_shell_command"], ["read_file"])

    def test_rejects_wildcards_and_duplicate_tools(self):
        with self.assertRaisesRegex(ValueError, "tool names"):
            render_gemini_role(self.role(), ["*"], ["*"])
        with self.assertRaisesRegex(ValueError, "duplicate"):
            render_gemini_role(self.role(), ["read_file", "read_file"], ["read_file"])


if __name__ == "__main__":
    unittest.main()
