import contextlib
import io
import unittest
from unittest.mock import patch

import yaml
try:
    import tomllib
except ImportError:  # Python 3.10
    import tomli as tomllib

from scripts import render_role


class RoleRendererCliTests(unittest.TestCase):
    def setUp(self):
        self.role = {
            "id": "code-reviewer",
            "name": "Code reviewer",
            "purpose": "Inspect changes for correctness and maintainability.",
            "activate_when": ["A non-trivial patch is ready"],
            "inputs": ["Diff", "Acceptance criteria"],
            "outputs": ["Prioritized findings"],
            "constraints": ["Review the actual diff."],
        }

    def invoke(self, arguments):
        arguments = [*arguments, "--host-version", "fixture-version-1.2.3", "--host-surface", "CLI", "--confirm-version-review"]
        stdout = io.StringIO()
        stderr = io.StringIO()
        with patch.object(render_role, "load_role", return_value=self.role):
            with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                code = render_role.main(arguments)
        return code, stdout.getvalue(), stderr.getvalue()

    def test_dispatches_each_supported_native_format(self):
        cases = [
            (
                ["--platform", "claude-code", "--role", "code-reviewer",
                 "--available-tool", "Read", "--allow-tool", "Read"],
                'name: "code-reviewer"',
            ),
            (
                ["--platform", "opencode", "--role", "code-reviewer",
                 "--available-action", "read", "--allow-permission", "read=src/**"],
                "mode: subagent",
            ),
            (
                ["--platform", "gemini-cli", "--role", "code-reviewer",
                 "--available-tool", "read_file", "--allow-tool", "read_file"],
                "kind: local",
            ),
            (
                ["--platform", "github-copilot-cli", "--role", "code-reviewer",
                 "--available-tool", "read", "--allow-tool", "read"],
                "strict-tools-list: true",
            ),
            (
                ["--platform", "antigravity", "--role", "code-reviewer",
                 "--available-tool", "read_file",
                 "--allow-tool", "read_file"],
                "excludeDefaultComponents: false",
            ),
        ]
        for arguments, expected in cases:
            with self.subTest(platform=arguments[1]):
                code, stdout, stderr = self.invoke(arguments)
                self.assertEqual(code, 0, stderr)
                self.assertIn(expected, stdout)
                self.assertIn("observed host version: fixture-version-1.2.3", stdout)
                self.assertIn("product surface: CLI", stdout)

    def test_generated_frontmatter_and_toml_parse_with_standard_format_parsers(self):
        cases = [
            (["--platform", "claude-code", "--role", "code-reviewer", "--available-tool", "Read", "--allow-tool", "Read"], "claude"),
            (["--platform", "opencode", "--role", "code-reviewer", "--available-action", "read", "--allow-permission", "read=src/**"], "opencode"),
            (["--platform", "gemini-cli", "--role", "code-reviewer", "--available-tool", "read_file", "--allow-tool", "read_file"], "gemini"),
            (["--platform", "github-copilot-cli", "--role", "code-reviewer", "--available-tool", "read", "--allow-tool", "read"], "copilot"),
            (["--platform", "antigravity", "--role", "code-reviewer", "--available-tool", "read_file", "--allow-tool", "read_file"], "antigravity"),
            (["--platform", "codex", "--role", "code-reviewer"], "codex"),
        ]
        for arguments, kind in cases:
            with self.subTest(kind=kind):
                code, output, stderr = self.invoke(arguments)
                self.assertEqual(code, 0, stderr)
                if kind == "codex":
                    parsed = tomllib.loads(output)
                    self.assertEqual(parsed["name"], "code-reviewer")
                    self.assertIn("developer_instructions", parsed)
                    self.assertNotIn("tools", parsed)
                else:
                    self.assertTrue(output.startswith("---\n"))
                    _, frontmatter, _ = output.split("---", 2)
                    parsed = yaml.safe_load(frontmatter)
                    self.assertEqual(parsed.get("name"), "code-reviewer" if kind != "opencode" else None)
                    if kind == "claude":
                        self.assertEqual(parsed["tools"], ["Read"])
                    elif kind == "gemini":
                        self.assertEqual(parsed["kind"], "local")
                        self.assertEqual(parsed["tools"], ["read_file"])
                    elif kind == "copilot":
                        self.assertEqual(parsed["target"], "github-copilot")
                        self.assertIs(parsed["strict-tools-list"], True)
                    elif kind == "antigravity":
                        self.assertEqual(parsed["tools"], ["read_file"])
                        self.assertIs(parsed["excludeDefaultComponents"], False)
                        self.assertIs(parsed["mainAgent"], False)
                        self.assertIs(parsed["subagent"], True)
                        self.assertEqual(parsed["model"], "inherit")
                        self.assertEqual(parsed["commandExecutionPolicy"], "sandbox")
                    elif kind == "opencode":
                        self.assertEqual(parsed["mode"], "subagent")
                        self.assertEqual(parsed["permissions"][0]["effect"], "deny")

    def test_each_renderer_has_explicit_manual_version_review_policy(self):
        for platform in ("claude-code", "opencode", "gemini-cli", "github-copilot-cli", "antigravity", "codex"):
            with self.subTest(platform=platform):
                policy = render_role.load_version_policy(platform)
                self.assertEqual(policy["mode"], "manual-review-required")
                self.assertIsNone(policy["minimum"])
                self.assertIsNone(policy["maximum"])

    def test_rejects_cross_platform_permission_arguments(self):
        cases = [
            ["--platform", "claude-code", "--role", "code-reviewer",
             "--available-action", "read", "--allow-permission", "read=src/**"],
            ["--platform", "opencode", "--role", "code-reviewer",
             "--available-tool", "Read", "--allow-tool", "Read"],
            ["--platform", "antigravity", "--role", "code-reviewer",
             "--available-action", "read", "--allow-permission", "read=src/**"],
        ]
        for arguments in cases:
            with self.subTest(arguments=arguments):
                code, stdout, stderr = self.invoke(arguments)
                self.assertEqual(code, 2)
                self.assertIn("cannot be used", stderr)
                self.assertEqual(stdout, "")

    def test_antigravity_preserves_default_prompt_and_message_tool(self):
        code, stdout, stderr = self.invoke([
            "--platform", "antigravity", "--role", "code-reviewer",
            "--available-tool", "read_file", "--allow-tool", "read_file",
        ])
        self.assertEqual(code, 0, stderr)
        _, frontmatter, body = stdout.split("---", 2)
        parsed = yaml.safe_load(frontmatter)
        self.assertEqual(parsed["tools"], ["read_file"])
        self.assertIs(parsed["excludeDefaultComponents"], False)
        self.assertIn("auto-provisioned send_message", body)

    def test_antigravity_rejects_unobserved_non_message_tools(self):
        code, stdout, stderr = self.invoke([
            "--platform", "antigravity", "--role", "code-reviewer",
            "--available-tool", "read_file",
            "--allow-tool", "read_file", "--allow-tool", "write_file",
            "--allow-tool", "send_message",
        ])
        self.assertEqual(code, 2)
        self.assertIn("not observed", stderr)
        self.assertEqual(stdout, "")

    def test_cli_refuses_existing_output_without_mutating_it(self):
        import tempfile
        from pathlib import Path

        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "existing.md"
            output.write_text("keep this file", encoding="utf-8")
            code, stdout, stderr = self.invoke([
                "--platform", "claude-code", "--role", "code-reviewer",
                "--available-tool", "Read", "--allow-tool", "Read",
                "--output", str(output),
            ])
            self.assertEqual(code, 2)
            self.assertIn("refusing to overwrite", stderr)
            self.assertEqual(output.read_text(encoding="utf-8"), "keep this file")
            self.assertEqual(stdout, "")


if __name__ == "__main__":
    unittest.main()
