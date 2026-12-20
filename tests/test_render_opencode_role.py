import tempfile
import unittest
from pathlib import Path

from scripts.render_role import render_opencode_role, write_output


class OpenCodeRoleRendererTests(unittest.TestCase):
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

    def test_renders_v2_subagent_with_default_deny_and_scoped_allow(self):
        rendered = render_opencode_role(
            self.role(),
            ["read=src/**", "grep=src/**", "glob=tests/**"],
            ["read", "grep", "glob", "shell", "edit"],
        )
        self.assertIn("mode: subagent", rendered)
        self.assertIn('  - action: "*"\n    resource: "*"\n    effect: deny', rendered)
        self.assertIn('action: "read"\n    resource: "src/**"\n    effect: allow', rendered)
        self.assertIn('action: "glob"\n    resource: "tests/**"\n    effect: allow', rendered)
        self.assertNotIn('action: "shell"', rendered)
        self.assertNotIn('action: "edit"', rendered)
        self.assertIn("last matching rule wins", rendered)

    def test_requires_explicit_permissions(self):
        with self.assertRaisesRegex(ValueError, "explicit --allow-permission"):
            render_opencode_role(self.role(), [], ["read"])

    def test_rejects_mutating_or_unbounded_permission(self):
        with self.assertRaisesRegex(ValueError, "read-oriented allowlist"):
            render_opencode_role(self.role(), ["edit=src/**"], ["edit"])
        with self.assertRaisesRegex(ValueError, "narrower than a global wildcard"):
            render_opencode_role(self.role(), ["read=*"], ["read"])

    def test_rejects_path_traversal_and_external_resources(self):
        for resource in ("../secrets/**", "/etc/**", "~/.ssh/**", "https://example.com/**"):
            with self.subTest(resource=resource):
                with self.assertRaisesRegex(ValueError, "project-relative"):
                    render_opencode_role(self.role(), [f"read={resource}"], ["read"])

    def test_rejects_actions_not_in_observed_inventory(self):
        with self.assertRaisesRegex(ValueError, "not observed"):
            render_opencode_role(self.role(), ["read=src/**"], ["grep"])

    def test_rejects_malformed_permission(self):
        with self.assertRaisesRegex(ValueError, "ACTION=RESOURCE"):
            render_opencode_role(self.role(), ["read"], ["read"])

    def test_refuses_to_overwrite_existing_output(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "role.md"
            target.write_text("existing", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "refusing to overwrite"):
                write_output(target, "replacement")
            self.assertEqual(target.read_text(encoding="utf-8"), "existing")


if __name__ == "__main__":
    unittest.main()
