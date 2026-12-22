#!/usr/bin/env python3
"""Read-only checks for one work/v1 directory. Python 3.11+ and PyYAML 6."""
import argparse
import json
import re
from datetime import date, datetime
from pathlib import Path
from urllib.parse import unquote
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

import yaml

CORE = ("SKILL.md", "STATE.md", "MEMORY.md")
DIRS = {"assets", "artifacts", "references", "deployments", "scripts"}
KINDS = ("workflow", "project", "task", "coach", "conversation", "opportunity")
OPEN = ("ready", "active", "blocked", "paused")
CLOSED = ("completed", "abandoned")
OUTCOMES = ("success", "no-op", "partial", "blocked", "failed")
CADENCE = ("cadence_frequency", "cadence_basis", "cadence_timezone")
POLICY = {"permissions", "permission_policy", "access_list", "grants", "allowed-tools",
          "allowed_effects", "permission_grants", "access_control_list"}


def text(value):
    return isinstance(value, str) and bool(value.strip())


def unique_map(pairs):
    result = {}
    for key, value in pairs:
        if not isinstance(key, str) or key in result:
            raise ValueError(f"Use unique string keys. Check {key!r}")
        result[key] = value
    return result


class Loader(yaml.SafeLoader):
    """Keep timestamps as written so that unknown precision is never filled in."""


Loader.add_constructor("tag:yaml.org,2002:timestamp", Loader.construct_scalar)
Loader.add_constructor("tag:yaml.org,2002:map",
                       lambda loader, node: unique_map(loader.construct_pairs(node)))


def reject_constant(token):
    raise ValueError(f"Replace invalid JSON value {token}")


class Review:
    def __init__(self, root):
        self.root = root.resolve()
        self.errors = []
        self.warnings = []
        self.reading = {}

    def error(self, location, message):
        self.errors.append(f"{location}: {message}")

    def warn(self, location, message):
        self.warnings.append(f"{location}: {message}")

    def local(self, relative, source):
        """Resolve exact spelling even on a case-insensitive filesystem."""
        current = self.root
        if relative.is_absolute() or ".." in relative.parts:
            self.error(source, f"Use a path inside the work item for {relative}")
            return None
        try:
            for part in relative.parts:
                names = {p.name for p in current.iterdir()}
                if part not in names:
                    self.error(source, f"Restore {relative} or correct its path and case")
                    return None
                current = current / part
                if not current.resolve().is_relative_to(self.root):
                    self.error(source, f"Keep {relative} inside the work item")
                    return None
            if not current.is_file():
                self.error(source, f"Expected a regular file at {relative}")
                return None
            return current
        except (OSError, RuntimeError) as exc:
            self.error(source, f"Check the path to {relative} ({exc})")
            return None

    def frontmatter(self, name, content):
        match = re.fullmatch(r"---[ \t]*\n(.*?)\n---[ \t]*(?:\n(.*))?", content, re.S)
        if not match:
            self.error(name, "Start with YAML between two --- lines followed by Markdown")
            return {}
        if not text(match[2]):
            self.error(name, "Add a Markdown body after the frontmatter")
        elif name == "SKILL.md":
            self.authoring(match[2])
        try:
            data = yaml.load(match[1], Loader=Loader)
        except (yaml.YAMLError, ValueError, OverflowError, RecursionError) as exc:
            self.error(name, f"Correct invalid YAML ({exc})")
            return {}
        if not isinstance(data, dict):
            self.error(name, "Use a YAML mapping for frontmatter")
            return {}
        return data

    def authoring(self, body):
        # Flag specific review candidates without a size limit on the entry point.
        prose = re.sub(r"(?ms)^ *(```|~~~).*?^ *\1[^\n]*", "", body)
        paragraphs = set()
        for part in re.split(r"\n\s*\n", prose):
            words = " ".join(part.split())
            if len(words.split()) >= 12 and words in paragraphs:
                self.warn("SKILL.md", "Check the repeated paragraph and remove duplicate instructions")
                break
            paragraphs.add(words)
        if re.search(r"(?i)\b(?:follow|read|see|procedure)\b[^\n]*\b(?:workflow|runner)\.md\b", prose):
            self.warn("SKILL.md", "Check whether essential steps are hidden behind a legacy "
                      "procedure. Keep them in the entry point")

    def policies(self, name, obj):
        pending, seen = [(name, obj)], set()
        while pending:
            path, value = pending.pop()
            if id(value) in seen:
                continue
            seen.add(id(value))
            if isinstance(value, list):
                pending.extend((f"{path}[{i}]", v) for i, v in enumerate(value))
            if isinstance(value, dict):
                for key, val in value.items():
                    effect_policy = (key == "effects" and isinstance(val, dict)
                                     and ("allowed" in val or "policy" in val))
                    if key in POLICY or effect_policy:
                        self.error(f"{path}.{key}", "Manage permissions outside the work item")
                    pending.append((f"{path}.{key}", val))

    def choice(self, name, value, choices):
        if value not in choices:
            self.error(name, "Use one of " + ", ".join(choices))

    def definition(self, skill):
        if skill.get("name") != self.root.name:
            self.error("SKILL.md.name", f"Match the directory name {self.root.name!r}")
        if not text(skill.get("description")):
            self.error("SKILL.md.description", "Supply a nonempty purpose")
        m = skill.get("metadata")
        if not isinstance(m, dict):
            self.error("SKILL.md.metadata", "Add a mapping with format and kind")
            return False
        for key, val in m.items():
            if not isinstance(val, str):
                self.error(f"SKILL.md.metadata.{key}", "Use a string value")
        self.choice("SKILL.md.metadata.format", m.get("format"), ("work/v1",))
        self.choice("SKILL.md.metadata.kind", m.get("kind"), KINDS)
        if not any(key in m for key in CADENCE):
            return False
        self.choice("SKILL.md.metadata.cadence_frequency", m.get(CADENCE[0]),
                    ("daily", "weekly", "monthly"))
        self.choice("SKILL.md.metadata.cadence_basis", m.get(CADENCE[1]),
                    ("success", "completion"))
        zone = m.get(CADENCE[2])
        try:
            if not text(zone):
                raise ValueError
            ZoneInfo(zone)
        except (ValueError, ZoneInfoNotFoundError, OSError):
            self.error("SKILL.md.metadata.cadence_timezone", "Supply a valid IANA zone")
        return True

    def timestamp(self, key, value):
        if text(value):
            try:
                if re.fullmatch(r"\d{4}-\d\d-\d\d", value):
                    date.fromisoformat(value)
                    self.warn(f"STATE.md.{key}", "Date-only evidence. Preserve legacy precision "
                              "in the body and supply an offset timestamp only when verified")
                if re.fullmatch(r"\d{4}-\d\d-\d\d[Tt ]\d\d:\d\d(?::\d\d(?:[.,]\d+)?)?"
                                r"(?:Z|[+-](?:[01]\d|2[0-3])(?::?[0-5]\d)?)", value):
                    stamp = datetime.fromisoformat(value)
                    if stamp.tzinfo is not None:
                        return stamp
            except (ValueError, OverflowError):
                pass
        self.error(f"STATE.md.{key}", "Use an ISO 8601 timestamp with an offset or Z")
        return None

    def continuity(self, state, cadence):
        status = state.get("status")
        self.choice("STATE.md.status", status, OPEN + CLOSED)
        if status in OPEN and not text(state.get("next_action")):
            self.error("STATE.md.next_action", "Describe where to resume")
        if status in CLOSED:
            for key in ("next_action", "blockers"):
                if key in state:
                    self.error(f"STATE.md.{key}", f"Omit for {status} work")
        elif status == "blocked" or "blockers" in state:
            blockers = state.get("blockers")
            if not isinstance(blockers, list) or not blockers or not all(map(text, blockers)):
                self.error("STATE.md.blockers", "Supply a nonempty list of obstacles"
                           + ("" if status == "blocked" else " or omit the field"))
        if "attention" in state and not text(state["attention"]):
            self.error("STATE.md.attention", "Describe a current request or omit the field")
        times = {}
        for key in ("archived_at", "last_completed_at", "last_success_at",
                    "cadence_started_at", "cadence_resumed_at"):
            if key in state:
                times[key] = self.timestamp(key, state[key])
                if key.startswith("cadence_") and not cadence:
                    self.error(f"STATE.md.{key}", "Omit without a configured cadence")
        if cadence and "cadence_started_at" not in state:
            self.error("STATE.md.cadence_started_at", "Record the actual activation time")
        start = times.get("cadence_started_at")
        resumed = times.get("cadence_resumed_at")
        if start and resumed and resumed < start:
            self.error("STATE.md.cadence_resumed_at", "Resumption cannot precede activation")
        if "last_run" not in state:
            if "last_success_at" in state:
                self.error("STATE.md.last_run", "Include the latest attempt when recording run success")
            return
        run = state["last_run"]
        if not isinstance(run, dict):
            self.error("STATE.md.last_run", "Supply an object with at and outcome")
            return
        self.choice("STATE.md.last_run.outcome", run.get("outcome"), OUTCOMES)
        at = self.timestamp("last_run.at", run.get("at"))
        success = times.get("last_success_at")
        if at and run.get("outcome") in ("success", "no-op") and at != success:
            self.error("STATE.md.last_success_at", "Match last_run.at for success or no-op")
        elif success and at and success > at:
            self.error("STATE.md.last_success_at", "Check the chronology of the latest attempt")

    def links(self, name, content):
        # Local Markdown links in the root documents. Embedded examples are inert.
        fence = None
        for num, line in enumerate(content.splitlines(), 1):
            marker = re.match(r"^\s*(`{3,}|~{3,})", line)
            if marker:
                if fence is None:
                    fence = marker[1]
                elif marker[1].startswith(fence):
                    fence = None
                continue
            if fence:
                continue
            for match in re.finditer(r"\]\(\s*(?:<([^>]+)>|([^\s)]+))", line):
                target = match[1] or match[2]
                if re.match(r"^(?:[a-zA-Z][\w+.-]*:|/|#)", target):
                    continue
                path = unquote(re.split("[?#]", target)[0])
                if path:
                    self.local(Path(path), f"{name}:{num}")

    def deployments(self, folder):
        for p in folder.rglob("*"):
            name = str(p.relative_to(self.root))
            if p.name.casefold() == "execution.json":
                self.error(name, "Remove the execution policy and manage permissions externally")
                continue
            if p.name.casefold() == "schedule.json" and p.name != "schedule.json":
                self.error(name, "Use the exact filename schedule.json")
            if p.suffix.lower() != ".json" or not self.local(p.relative_to(self.root), name):
                continue
            try:
                obj = json.loads(p.read_text(encoding="utf-8"), object_pairs_hook=unique_map,
                                 parse_constant=reject_constant)
                self.policies(name, obj)
            except (OSError, ValueError, RecursionError) as exc:
                self.error(name, f"Check the JSON document ({exc})")

    def check(self, required=()):
        for entry in self.root.iterdir():
            if entry.name in CORE:
                continue
            if entry.name not in DIRS or not entry.is_dir():
                self.error(entry.name, "Use only the three root files and five permitted directories")
            elif not entry.resolve().is_relative_to(self.root):
                self.error(entry.name, "Keep supporting material inside the item")
            elif entry.name == "deployments":
                self.deployments(entry)
        data = {}
        for name in CORE:
            p = self.local(Path(name), name)
            if not p:
                continue
            try:
                raw = p.read_bytes()
                self.reading[name] = len(raw)
                content = raw.decode("utf-8-sig").replace("\r\n", "\n")
            except (OSError, UnicodeError) as exc:
                self.error(name, f"Supply readable UTF-8 Markdown ({exc})")
                continue
            self.links(name, content)
            if name == "MEMORY.md":
                if not text(content):
                    self.warn(name, "Use # Memory if no durable decisions exist yet")
                continue
            data[name] = self.frontmatter(name, content)
            self.policies(name, data[name])
        cadence = self.definition(data["SKILL.md"]) if "SKILL.md" in data else False
        if "STATE.md" in data:
            self.continuity(data["STATE.md"], cadence)
        for name in required:
            path = Path(name)
            p = self.local(path, "--required")
            if p:
                self.reading[str(path)] = p.stat().st_size
        return self


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("item", type=Path)
    parser.add_argument("--required", action="append", default=[], metavar="RELATIVE_PATH",
                        help="Also check and count this required resume input (repeatable)")
    args = parser.parse_args()
    try:
        result = Review(args.item).check(args.required)
    except (OSError, RuntimeError, ValueError) as exc:
        parser.error(f"Cannot inspect {args.item}: {exc}")
    for messages, label in ((result.errors, "ERROR"), (result.warnings, "WARNING")):
        for message in messages:
            print(f"{label} {message}")
    print(f"Resume inputs ({len(result.reading)} files, {sum(result.reading.values())} bytes): "
          + ", ".join(result.reading))
    print(f"Structural checks: {len(result.errors)} errors, {len(result.warnings)} warnings")
    return int(bool(result.errors))


if __name__ == "__main__":
    raise SystemExit(main())
