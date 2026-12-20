#!/usr/bin/env python3
"""Create verified Git-commit snapshots and isolated benchmark workspaces.

Only committed Git content is archived. No project code, hooks, package managers,
or agents are executed. Existing destinations are never overwritten.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path, PurePosixPath

FORMAT = "agent-atlas-benchmark-snapshot"
VERSION = 1
ARCHIVE_NAME = "source.tar"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git(repo: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo), *args], check=False, capture_output=True, text=True
    )
    if result.returncode:
        raise ValueError(result.stderr.strip() or f"git {' '.join(args)} failed")
    return result.stdout.strip()


def archive_for(repo: Path, commit: str) -> bytes:
    result = subprocess.run(
        ["git", "-C", str(repo), "archive", "--format=tar", commit],
        check=False, capture_output=True,
    )
    if result.returncode:
        raise ValueError(result.stderr.decode("utf-8", "replace").strip() or "git archive failed")
    if not result.stdout:
        raise ValueError("git archive produced an empty snapshot")
    return result.stdout


def validate_archive(data: bytes) -> list[tarfile.TarInfo]:
    try:
        archive = tarfile.open(fileobj=io.BytesIO(data), mode="r:")
        members = archive.getmembers()
    except (tarfile.TarError, OSError) as exc:
        raise ValueError(f"invalid snapshot archive: {exc}") from exc
    for member in members:
        name = member.name
        path = PurePosixPath(name)
        if not name or path.is_absolute() or chr(92) in name or any(part in ("", ".", "..") for part in path.parts):
            raise ValueError(f"unsafe archive path: {name!r}")
        if not (member.isdir() or member.isfile()):
            raise ValueError(f"unsupported archive entry type for {name!r}; symlinks and special files are refused")
        if member.mode & 0o6000:
            raise ValueError(f"setuid/setgid mode refused for {name!r}")
    return members


def extract_archive(data: bytes, destination: Path) -> None:
    members = validate_archive(data)
    root = destination.resolve()
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:") as archive:
        for member in members:
            relative = PurePosixPath(member.name)
            target = root.joinpath(*relative.parts)
            if not target.resolve().is_relative_to(root):
                raise ValueError(f"archive path escapes destination: {member.name!r}")
            if member.isdir():
                target.mkdir(parents=True, exist_ok=True)
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            source = archive.extractfile(member)
            if source is None:
                raise ValueError(f"cannot read archive member {member.name!r}")
            with target.open("xb") as output:
                shutil.copyfileobj(source, output)
            target.chmod(member.mode & 0o777)


def snapshot_manifest(repo: Path, commit: str, archive: bytes) -> dict[str, Any]:
    tree = git(repo, "rev-parse", f"{commit}^{{tree}}")
    return {
        "format": FORMAT,
        "format_version": VERSION,
        "source": "local Git repository; absolute path intentionally omitted",
        "commit": commit,
        "tree": tree,
        "archive": ARCHIVE_NAME,
        "archive_sha256": sha256(archive),
        "content_policy": "tracked files at the selected commit only",
        "submodules": "git archive does not include submodule contents",
        "symlinks": "refused during extraction; snapshots containing symlinks cannot be used as workspaces",
    }


def read_verified(snapshot: Path) -> tuple[dict[str, Any], bytes]:
    manifest_path = snapshot / "manifest.json"
    archive_path = snapshot / ARCHIVE_NAME
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        data = archive_path.read_bytes()
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read snapshot: {exc}") from exc
    if manifest.get("format") != FORMAT or manifest.get("format_version") != VERSION:
        raise ValueError("unsupported snapshot manifest format/version")
    if sha256(data) != manifest.get("archive_sha256"):
        raise ValueError("snapshot archive SHA-256 mismatch; refusing to use modified evidence")
    validate_archive(data)
    return manifest, data


def command_create(args: argparse.Namespace) -> int:
    repo = Path(args.repository).resolve()
    destination = Path(args.output).resolve()
    if destination.exists():
        raise ValueError(f"destination already exists; refusing overwrite: {destination}")
    if not repo.is_dir():
        raise ValueError(f"repository directory does not exist: {repo}")
    commit = git(repo, "rev-parse", "--verify", f"{args.commit}^{{commit}}")
    archive = archive_for(repo, commit)
    validate_archive(archive)
    manifest = snapshot_manifest(repo, commit, archive)
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = Path(tempfile.mkdtemp(prefix=f".{destination.name}.", dir=destination.parent))
    try:
        (temporary / ARCHIVE_NAME).write_bytes(archive)
        (temporary / "manifest.json").write_text(
            json.dumps(manifest, indent=2, ensure_ascii=False) + chr(10), encoding="utf-8"
        )
        (temporary / ARCHIVE_NAME).chmod(0o444)
        (temporary / "manifest.json").chmod(0o444)
        temporary.rename(destination)
    except Exception:
        shutil.rmtree(temporary, ignore_errors=True)
        raise
    print(f"Created snapshot {destination}")
    print(f"Commit: {commit}")
    print(f"Archive SHA-256: {manifest['archive_sha256']}")
    return 0


def command_verify(args: argparse.Namespace) -> int:
    manifest, _ = read_verified(Path(args.snapshot).resolve())
    print(f"Valid snapshot: {manifest['commit']} ({manifest['archive_sha256']})")
    return 0



def workspace_digest(root: Path) -> str:
    hasher = hashlib.sha256()
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"workspace contains an unexpected symlink: {path}")
        if path.is_dir():
            continue
        if not path.is_file():
            raise ValueError(f"workspace contains an unsupported file: {path}")
        relative = path.relative_to(root).as_posix()
        if relative == ".atlas-benchmark-provenance.json":
            continue
        entries = (
            relative.encode("utf-8"),
            f"{path.stat().st_mode & 0o777:o}".encode("ascii"),
            path.read_bytes(),
        )
        for entry in entries:
            hasher.update(len(entry).to_bytes(8, "big"))
            hasher.update(entry)
    return hasher.hexdigest()

def command_workspace(args: argparse.Namespace) -> int:
    manifest, archive = read_verified(Path(args.snapshot).resolve())
    destination = Path(args.output).resolve()
    if destination.exists():
        raise ValueError(f"workspace destination already exists; refusing overwrite: {destination}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = Path(tempfile.mkdtemp(prefix=f".{destination.name}.", dir=destination.parent))
    try:
        extract_archive(archive, temporary)
        workspace_sha256 = workspace_digest(temporary)
        (temporary / ".atlas-benchmark-provenance.json").write_text(
            json.dumps({
                "snapshot_commit": manifest["commit"],
                "snapshot_tree": manifest["tree"],
                "snapshot_archive_sha256": manifest["archive_sha256"],
                "workspace_sha256": workspace_sha256,
            }, indent=2) + chr(10),
            encoding="utf-8",
        )
        temporary.rename(destination)
    except Exception:
        shutil.rmtree(temporary, ignore_errors=True)
        raise
    print(f"Created isolated workspace {destination}")
    print(f"Source commit: {manifest['commit']}")
    print("No project code was executed; existing destinations are never overwritten.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    create = commands.add_parser("create", help="snapshot committed content at a fixed Git commit")
    create.add_argument("--repository", required=True)
    create.add_argument("--commit", default="HEAD")
    create.add_argument("--output", required=True)
    create.set_defaults(handler=command_create)
    verify = commands.add_parser("verify", help="verify snapshot archive integrity and safety")
    verify.add_argument("snapshot")
    verify.set_defaults(handler=command_verify)
    workspace = commands.add_parser("workspace", help="create a fresh workspace from a verified snapshot")
    workspace.add_argument("snapshot")
    workspace.add_argument("--output", required=True)
    workspace.set_defaults(handler=command_workspace)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        return args.handler(args)
    except (KeyError, OSError, TypeError, ValueError, tarfile.TarError) as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
