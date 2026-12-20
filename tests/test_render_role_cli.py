import contextlib
import io
import unittest
from unittest.mock import patch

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
        ]
        for arguments, expected in cases:
            with self.subTest(platform=arguments[1]):
                code, stdout, stderr = self.invoke(arguments)
                self.assertEqual(code, 0, stderr)
                self.assertIn(expected, stdout)
                self.assertIn("observed host version: fixture-version-1.2.3", stdout)
                self.assertIn("product surface: CLI", stdout)

    def test_each_renderer_has_explicit_manual_version_review_policy(self):
        for platform in ("claude-code", "opencode", "gemini-cli", "github-copilot-cli", "codex"):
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
        ]
        for arguments in cases:
            with self.subTest(arguments=arguments):
                code, stdout, stderr = self.invoke(arguments)
                self.assertEqual(code, 2)
                self.assertIn("cannot be used", stderr)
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
