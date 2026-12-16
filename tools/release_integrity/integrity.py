"""Draft release inventory and verification (Python standard library only)."""
import argparse
import hashlib
import json
import re
from pathlib import Path, PurePosixPath

MANIFEST = "manifest.json"
SHA256 = re.compile(r"[0-9a-f]{64}")
COMMIT = re.compile(r"[0-9a-f]{40}")


def inventory(root):
    root = Path(root)
    if not root.is_dir() or root.is_symlink():
        raise ValueError("root must be a real directory")
    rows = []
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root).as_posix()
        if path.is_symlink():
            raise ValueError(f"symlink not allowed: {relative}")
        if path.is_dir():
            continue
        if not path.is_file():
            raise ValueError(f"unsupported file: {relative}")
        if relative == MANIFEST:
            continue
        with path.open("rb") as handle:
            digest = hashlib.file_digest(handle, "sha256").hexdigest()
        rows.append({"path": relative, "size": path.stat().st_size, "sha256": digest})
    if not rows:
        raise ValueError("empty package")
    return rows


def create(root, model, ontology_commit):
    if not model.strip() or not COMMIT.fullmatch(ontology_commit):
        raise ValueError("model and full lowercase ontology commit required")
    return {"schema_version": 1, "status": "draft", "model": model,
            "ontology_commit": ontology_commit, "files": inventory(root)}


def verify(root, manifest):
    if (not isinstance(manifest, dict) or manifest.get("schema_version") != 1
            or manifest.get("status") != "draft"
            or not isinstance(manifest.get("model"), str) or not manifest["model"].strip()
            or not isinstance(manifest.get("ontology_commit"), str)
            or not COMMIT.fullmatch(manifest["ontology_commit"])):
        raise ValueError("invalid draft manifest metadata")
    expected = {}
    for row in manifest.get("files", []):
        if not isinstance(row, dict) or not isinstance(row.get("path"), str):
            raise ValueError("invalid manifest entry")
        path = row["path"]
        pure = PurePosixPath(path)
        if (pure.is_absolute() or not pure.parts or ".." in pure.parts
                or pure.as_posix() != path or "\\" in path or path == MANIFEST
                or path in expected):
            raise ValueError(f"invalid or duplicate path: {path}")
        if (type(row.get("size")) is not int or row["size"] < 0
                or not isinstance(row.get("sha256"), str)
                or not SHA256.fullmatch(row["sha256"])):
            raise ValueError(f"invalid metadata for {path}")
        expected[path] = row
    actual = {row["path"]: row for row in inventory(root)}
    errors = ([f"missing: {path}" for path in sorted(expected.keys() - actual.keys())]
              + [f"unexpected: {path}" for path in sorted(actual.keys() - expected.keys())]
              + [f"modified: {path}" for path in sorted(expected.keys() & actual.keys())
                 if expected[path] != actual[path]])
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    generate = sub.add_parser("create")
    generate.add_argument("root", type=Path)
    generate.add_argument("--model", required=True)
    generate.add_argument("--ontology-commit", required=True)
    check = sub.add_parser("verify")
    check.add_argument("root", type=Path)
    args = parser.parse_args()
    try:
        path = args.root / MANIFEST
        if args.command == "create":
            data = create(args.root, args.model, args.ontology_commit)
            # Exclusive mode: never replace a previously generated manifest.
            with path.open("x", encoding="utf-8") as handle:
                json.dump(data, handle, indent=2, ensure_ascii=False)
                handle.write("\n")
            print(f"Draft inventory: {len(data['files'])} files")
        else:
            if path.is_symlink():
                raise ValueError("manifest symlink not allowed")
            issues = verify(args.root, json.loads(path.read_text(encoding="utf-8")))
            if issues:
                print("\n".join(issues))
                return 1
            print("Draft inventory integrity verified")
    except (OSError, ValueError, TypeError) as error:
        print(f"ERROR: {error}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
