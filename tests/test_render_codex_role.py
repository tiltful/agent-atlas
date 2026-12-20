import contextlib
import io
import json
import unittest
from unittest.mock import patch

from scripts import render_role


class CodexRoleRendererTests(unittest.TestCase):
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

    def test_renders_native_toml_fields_and_preserves_role_contract(self):
        rendered = render_role.render_codex_role(self.role)
        values = {
            line.split("=", 1)[0].strip(): json.loads(line.split("=", 1)[1].strip())
            for line in rendered.splitlines() if "=" in line
        }
        self.assertEqual(values["name"], "code-reviewer")
        self.assertIn("Code reviewer", values["description"])
        self.assertIn("Inspect changes for correctness", values["developer_instructions"])
        self.assertIn("Prioritized findings", values["developer_instructions"])
        self.assertIn("inherits the parent session's permissions", values["developer_instructions"])
        self.assertNotIn("tools", values)
        self.assertNotIn("sandbox_mode", values)

    def test_cli_dispatches_codex_without_tool_grant_arguments(self):
        stdout = io.StringIO()
        stderr = io.StringIO()
        with patch.object(render_role, "load_role", return_value=self.role):
            with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                code = render_role.main(["--platform", "codex", "--role", "code-reviewer", "--host-version", "0.1.0", "--host-surface", "CLI", "--confirm-version-review"])
        self.assertEqual(code, 0, stderr.getvalue())
        self.assertIn("observed host version: 0.1.0", stdout.getvalue())
        self.assertIn("product surface: CLI", stdout.getvalue())
        self.assertIn('name = "code-reviewer"', stdout.getvalue())
        self.assertIn("developer_instructions =", stdout.getvalue())

    def test_cli_requires_exact_host_version_and_manual_review_confirmation(self):
        for extra_args, expected in (([], "--host-version"), (["--host-version", "0.1.0", "--host-surface", "CLI"], "--confirm-version-review")):
            stdout = io.StringIO()
            stderr = io.StringIO()
            with patch.object(render_role, "load_role", return_value=self.role):
                with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                    code = render_role.main(["--platform", "codex", "--role", "code-reviewer", *extra_args])
            self.assertEqual(code, 2)
            self.assertIn(expected, stderr.getvalue())
            self.assertEqual(stdout.getvalue(), "")

    def test_cli_requires_exact_product_surface(self):
        stdout = io.StringIO()
        stderr = io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            code = render_role.main(["--platform", "codex", "--role", "code-reviewer", "--host-version", "1.2.3", "--confirm-version-review"])
        self.assertEqual(code, 2)
        self.assertIn("--host-surface", stderr.getvalue())
        self.assertEqual(stdout.getvalue(), "")

    def test_cli_rejects_whitespace_padded_host_version(self):
        stdout = io.StringIO()
        stderr = io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            code = render_role.main(["--platform", "codex", "--role", "code-reviewer", "--host-version", " 1.2 ", "--host-surface", "CLI", "--confirm-version-review"])
        self.assertEqual(code, 2)
        self.assertIn("exact, non-empty version", stderr.getvalue())

    def test_cli_rejects_tool_allowlist_that_codex_cannot_enforce(self):
        stdout = io.StringIO()
        stderr = io.StringIO()
        with patch.object(render_role, "load_role", return_value=self.role):
            with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                code = render_role.main([
                    "--platform", "codex", "--role", "code-reviewer",
                    "--available-tool", "read", "--allow-tool", "read",
                    "--host-version", "0.1.0", "--host-surface", "CLI", "--confirm-version-review",
                ])
        self.assertEqual(code, 2)
        self.assertIn("inherit parent permissions", stderr.getvalue())
        self.assertEqual(stdout.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
