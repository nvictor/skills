"""Read-only work inventory and drift check. No package code is executed."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
import sys
import unicodedata
import yaml

GROUPS = dict(workflows="workflow", coaches="coach", tasks="task",
              conversations="conversation", opportunities="opportunity")
FIELDS = {"workflow_file":"workflow", "prompt_file":"coach", "task_file":"task",
          "conversation_file":"conversation", "opportunity_file":"opportunity"}


def children(path):
    entries = {}
    for f in sorted(path.iterdir()):
        key = unicodedata.normalize("NFC", f.name).casefold()
        if key in entries or f.is_symlink() or not (f.is_file() or f.is_dir()):
            raise ValueError(f"unsafe entry or case collision at {f.name}")
        entries[key] = f
    return entries


def fingerprint(folder):
    digest = hashlib.sha256()
    count = 0
    size = 0
    def walk(p):
        nonlocal count, size
        for f in children(p).values():
            st = f.stat()
            digest.update(json.dumps([f.relative_to(folder).as_posix(), stat.S_IMODE(st.st_mode),
                                      f.is_dir()]).encode())
            if f.is_dir():
                walk(f)
            else:
                count += 1
                size += st.st_size
                with f.open("rb") as stream:
                    digest.update(hashlib.file_digest(stream, "sha256").digest())
                if f.stat().st_mtime_ns != st.st_mtime_ns:
                    raise ValueError("file changed during scan")
    walk(folder)
    return dict(files=count, bytes=size, sha256=digest.hexdigest())


def classify(folder, group):
    files = children(folder)
    def require(name):
        f = files.get(name)
        if not f or not f.is_file() or not f.stat().st_size:
            raise ValueError(f"missing or empty {name}")
        return f
    if "manifest.json" in files:
        if "skill.md" in files:
            raise ValueError("conflicting entry points")
        m = json.loads(require("manifest.json").read_text(encoding="utf-8"))
        keys = [k for k in FIELDS if k in m]
        if len(keys) != 1 or m.get("id") != folder.name:
            raise ValueError("ambiguous profile or mismatched identifier")
        kind = FIELDS[keys[0]]
        required = [keys[0], "state_file", "runner_file"]
        if kind == "conversation":
            required.append("memory_file")
        paths = set()
        for key in set(required).union(k for k in m if k.endswith("_file")):
            name = m.get(key)
            if not isinstance(name, str) or not name or '..' in Path(name).parts or Path(name).is_absolute():
                raise ValueError(f"invalid {key}")
            p = folder / name
            if not p.is_file() or p.resolve() in paths or not p.stat().st_size:
                raise ValueError(f"missing or duplicate {key}")
            paths.add(p.resolve())
        layout = "manifest"
    else:
        meta = {}
        if "skill.md" in files:
            body = require("skill.md").read_text(encoding="utf-8")
            if body.startswith("---\n"):
                parts = body.split("\n---", 1)
                if len(parts) != 2:
                    raise ValueError("unterminated header")
                meta = yaml.safe_load(parts[0][4:]).get("metadata", {})
        if "format" in meta:
            if meta["format"] != "work/v1" or meta.get("kind") not in GROUPS.values():
                raise ValueError("unknown version or profile")
            layout, kind = "work/v1", meta["kind"]
        elif "workflow.md" in files or ("skill.md" in files and
                (group == "workflow" or meta.get("kind") == "workflow")):
            layout, kind = "unversioned", "workflow"
            if "workflow.md" in files:
                require("workflow.md")
        else:
            raise ValueError("unrecognized layout")
        require("state.md")
        require("memory.md")
    if group and group != kind:
        raise ValueError("profile and group conflict")
    return dict(kind=kind, layout=layout)


def scan(root):
    top = children(root)
    if any(k in top for k in ("manifest.json","skill.md","workflow.md")):
        folders = [(root, GROUPS.get(root.parent.name))]
    elif root.name in GROUPS:
        folders = [(f, GROUPS[root.name]) for f in top.values() if f.is_dir()]
    else:
        folders = [(f, GROUPS[g]) for g, p in top.items() if g in GROUPS and p.is_dir()
                   for f in children(p).values() if f.is_dir()]
    if not folders:
        raise ValueError("no recognized work groups or packages")
    results = {}
    for folder, group in folders:
        key = str(folder.relative_to(root)) if folder != root else folder.name
        row = results[key] = {}
        try:
            row.update(fingerprint(folder))
            row.update(classify(folder, group))
        except (OSError, ValueError, TypeError, AttributeError, yaml.YAMLError) as exc:
            row["issue"] = str(exc) if type(exc) is ValueError else type(exc).__name__
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--compare", type=Path)
    args = parser.parse_args()
    try:
        root = args.root.expanduser()
        if root.is_symlink():
            raise ValueError("select an actual directory")
        result = scan(root.resolve(strict=True))
        if args.compare:
            previous = json.loads(args.compare.read_text(encoding="utf-8"))
            if not isinstance(previous, dict):
                raise ValueError("invalid inventory")
            changed = sorted(k for k in result.keys() | previous.keys() if result.get(k) != previous.get(k))
            print(json.dumps({"changed":changed}, indent=2))
            if changed:
                return 1
        else:
            print(json.dumps(result, indent=2, sort_keys=True))
        return 2 if any("issue" in v for v in result.values()) else 0
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    sys.exit(main())
