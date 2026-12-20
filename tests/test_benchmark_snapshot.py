"""Security and reproducibility tests for benchmark snapshots."""
import hashlib
import io
import json
import subprocess
import sys
import tarfile
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "benchmark_snapshot.py"


def run_cli(*args):
    return subprocess.run([sys.executable, str(SCRIPT), *args], text=True, capture_output=True, check=False)


def git(repo, *args):
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True)


class SnapshotTests(unittest.TestCase):
    def make_repo(self, root):
        repo = root / "repo"
        repo.mkdir()
        git(repo, "init", "-q")
        git(repo, "config", "user.email", "atlas-tests@example.invalid")
        git(repo, "config", "user.name", "Atlas Tests")
        (repo / "tracked.txt").write_text("committed\n", encoding="utf-8")
        git(repo, "add", "tracked.txt")
        git(repo, "commit", "-qm", "initial")
        (repo / "untracked-secret.txt").write_text("not included", encoding="utf-8")
        return repo

    def test_snapshot_is_commit_pinned_and_excludes_untracked_files(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            repo = self.make_repo(root)
            snapshot = root / "snapshot"
            result = run_cli("create", "--repository", str(repo), "--output", str(snapshot))
            self.assertEqual(result.returncode, 0, result.stderr)
            manifest = json.loads((snapshot / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["commit"], subprocess.check_output(
                ["git", "-C", str(repo), "rev-parse", "HEAD"], text=True
            ).strip())
            self.assertEqual(hashlib.sha256((snapshot / "source.tar").read_bytes()).hexdigest(),
                             manifest["archive_sha256"])
            second_snapshot = root / "snapshot-second"
            second = run_cli("create", "--repository", str(repo), "--commit", manifest["commit"],
                             "--output", str(second_snapshot))
            self.assertEqual(second.returncode, 0, second.stderr)
            self.assertEqual((second_snapshot / "source.tar").read_bytes(), (snapshot / "source.tar").read_bytes())
            workspace = root / "workspace"
            result = run_cli("workspace", str(snapshot), "--output", str(workspace))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual((workspace / "tracked.txt").read_text(encoding="utf-8"), "committed\n")
            provenance = json.loads((workspace / ".atlas-benchmark-provenance.json").read_text(encoding="utf-8"))
            self.assertRegex(provenance["workspace_sha256"], r"^[0-9a-f]{64}$")
            self.assertFalse((workspace / "untracked-secret.txt").exists())

    def test_existing_destinations_are_never_overwritten(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            repo = self.make_repo(root)
            snapshot = root / "snapshot"
            self.assertEqual(run_cli("create", "--repository", str(repo), "--output", str(snapshot)).returncode, 0)
            marker = snapshot / "keep"
            marker.chmod(0o644) if marker.exists() else None
            workspace = root / "workspace"
            workspace.mkdir()
            (workspace / "keep").write_text("safe", encoding="utf-8")
            result = run_cli("workspace", str(snapshot), "--output", str(workspace))
            self.assertEqual(result.returncode, 2)
            self.assertEqual((workspace / "keep").read_text(encoding="utf-8"), "safe")

    def test_modified_snapshot_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            repo = self.make_repo(root)
            snapshot = root / "snapshot"
            self.assertEqual(run_cli("create", "--repository", str(repo), "--output", str(snapshot)).returncode, 0)
            archive = snapshot / "source.tar"
            archive.chmod(0o644)
            archive.write_bytes(b"tampered")
            result = run_cli("verify", str(snapshot))
            self.assertEqual(result.returncode, 2)
            self.assertIn("SHA-256 mismatch", result.stderr)

    def test_archive_path_traversal_and_symlinks_are_rejected(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("benchmark_snapshot", SCRIPT)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        for name, kind in (("../escape", tarfile.REGTYPE), ("..\\\\escape", tarfile.REGTYPE), ("link", tarfile.SYMTYPE)):
            buffer = io.BytesIO()
            with tarfile.open(fileobj=buffer, mode="w") as archive:
                member = tarfile.TarInfo(name)
                member.type = kind
                if kind == tarfile.REGTYPE:
                    member.size = 1
                    archive.addfile(member, io.BytesIO(b"x"))
                else:
                    member.linkname = "../../outside"
                    archive.addfile(member)
            with self.assertRaises(ValueError):
                module.validate_archive(buffer.getvalue())


if __name__ == "__main__":
    unittest.main()
