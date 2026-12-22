"""Run with python3 -B scripts/test_validate_work.py in a PyYAML environment."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import yaml

from validate_work import Review


AT = "2026-12-14T00:00:00-05:00"
LATER = "2026-12-16T08:00:00-05:00"
CADENCE = dict(cadence_frequency="weekly", cadence_basis="completion",
               cadence_timezone="America/New_York")


class WorkValidation(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "example"
        self.root.mkdir()
        self.meta = {"format": "work/v1", "kind": "workflow"}
        self.state = {"status": "ready", "next_action": "Check the draft."}
        self.skill = {"name": "example", "description": "Review a draft.", "metadata": self.meta}
        self.write("MEMORY.md", "# Memory\n")
        self.save()

    def write(self, name, content):
        p = self.root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")

    def save(self, extra=""):
        for path, data, body in (("SKILL.md", self.skill, "Review the draft.\n" + extra),
                                  ("STATE.md", self.state, "# State\n")):
            self.write(path, "---\n" + yaml.safe_dump(data) + "---\n" + body)

    def check(self, *required):
        return Review(self.root).check(required)

    def valid(self):
        self.save()
        self.assertEqual(self.check().errors, [])

    def invalid(self, hint):
        self.save()
        self.assertIn(hint, str(self.check().errors))

    def snapshot(self):
        return {p.relative_to(self.root): (p.stat().st_mtime_ns, p.read_bytes())
                for p in self.root.rglob("*") if p.is_file()}

    def test_profiles_and_identity(self):
        for kind in ("workflow", "project", "task", "coach", "opportunity", "conversation"):
            self.meta["kind"] = kind
            self.valid()
        self.meta["kind"] = "automation"
        self.invalid("kind")
        self.skill["name"] = "wrong"
        self.invalid("name")
        self.meta["format"] = "work/v2"
        self.invalid("format")
        self.skill["description"] = " "
        self.invalid("description")

    def test_project_sections_are_guidance(self):
        self.meta["kind"] = "project"
        self.state["status"] = "active"
        self.valid()
        self.write("STATE.md", "---\n" + yaml.safe_dump(self.state) + "---\n# State\n\n"
                   "## Current focus\nCompare structures.\n\n## Milestones\n- Open: one tested chapter\n\n"
                   "## Proposals\n- Agent: organize by technique. Not accepted.\n")
        self.assertEqual(self.check().errors, [])
        self.assertEqual(self.check().warnings, [])
        self.state.pop("next_action")
        self.invalid("next_action")

    def test_lifecycle(self):
        for status in ("ready", "active", "paused", "blocked"):
            self.state = dict(status=status, next_action="Get a sample.", blockers=["No sample"])
            self.valid()
            self.state.pop("next_action")
            self.invalid("next_action")
        self.state = dict(status="blocked", next_action="Read a sample.")
        self.invalid("blockers")
        for status in ("completed", "abandoned"):
            self.state = dict(status=status, archived_at=AT)
            self.valid()
            self.state.update(next_action="Resume", blockers=["Obsolete"])
            self.invalid("blockers")
            self.invalid("next_action")

    def test_optional_fields(self):
        self.state["attention"] = "Review the draft."
        self.valid()
        for key, value in [("blockers", []), ("blockers", [None]), ("attention", 4),
                           ("status", "archived"), ("archived_at", "2026-12-31T10:00:00")]:
            with self.subTest(key=key, value=value):
                self.state[key] = value
                self.invalid(key)
                self.state.pop(key)

    def test_malformed_offset(self):
        self.state["archived_at"] = "2026-12-14T12:00:00+01:99"
        self.invalid("archived_at")

    def test_attempts(self):
        self.meta["kind"] = "task"
        for result in ("success", "no-op"):
            self.state.update(last_run=dict(at=AT, outcome=result),
                              last_success_at="2026-12-14T05:00:00Z")
            self.valid()
            self.state.pop("last_success_at")
            self.invalid("last_success_at")
        for result in ("partial", "blocked", "failed"):
            self.state.update(last_run=dict(at=LATER, outcome=result), last_success_at=AT)
            self.valid()
        self.state["last_run"]["outcome"] = "skipped"
        self.invalid("outcome")
        self.state["last_run"] = dict(at=AT, outcome="blocked")
        self.state["last_success_at"] = LATER
        self.invalid("last_success_at")

    def test_cadence(self):
        self.meta.update(CADENCE)
        self.invalid("cadence_started_at")
        self.state.update(cadence_started_at=AT, last_completed_at=AT, cadence_resumed_at=LATER)
        self.valid()
        for key in CADENCE:
            self.meta.pop(key)
            self.invalid(key)
            self.meta.update(CADENCE)
        for key, bad in [("cadence_timezone", "No/Such"), ("cadence_frequency", "yearly"),
                         ("cadence_basis", "attempt")]:
            self.meta[key] = bad
            self.invalid(key)
            self.meta.update(CADENCE)
        self.state.update(cadence_started_at=LATER, cadence_resumed_at=AT)
        self.invalid("cadence_resumed_at")
        for key in CADENCE:
            self.meta.pop(key)
        self.invalid("cadence_started_at")

    def test_malformed(self):
        for payload in ["status: active\nstatus: completed", "[bad", "[]",
                        "status: {x: y}", "status: !bad 1", "status: &loop [*loop]"]:
            self.write("STATE.md", f"---\n{payload}\n---\n# State\n")
            self.assertTrue(self.check().errors)
        self.write("STATE.md", "---\nstatus: completed\n---\n")
        self.assertTrue(self.check().errors)

    def test_date_only_evidence(self):
        self.state["last_completed_at"] = "2026-12-12"
        self.invalid("last_completed_at")
        self.assertTrue(self.check().warnings)
        self.state.pop("last_completed_at")
        self.valid()

    def test_required_reading_and_exact_case(self):
        self.write("references/A.md", "ü")
        self.save("[source](references/A.md)\n" + "example " * 250)
        self.assertEqual(self.check().errors, [])
        self.assertEqual(sum(self.check("references/A.md").reading.values()),
                         sum(len(data) for _, data in self.snapshot().values()))
        self.assertTrue(self.check("references/a.md").errors)
        self.save("[source](references/no.md)")
        self.assertTrue(self.check().errors)
        self.save()
        (self.root / "STATE.md").rename(self.root / "state.md")
        self.assertTrue(self.check().errors)

    def test_authoring_warnings_do_not_invalidate(self):
        paragraph = "Explain what changed and keep the unreviewed draft available for the next session."
        self.write("references/workflow.md", "Supporting details")
        self.save(f"Read [details](references/workflow.md).\n\n{paragraph}\n\n{paragraph}")
        review = self.check("references/workflow.md")
        self.assertFalse(review.errors)
        self.assertEqual(len(review.warnings), 2)

    def test_bindings(self):
        self.write("deployments/schedule.json", '{"frequency":"weekly"}')
        self.write("deployments/example.json", json.dumps({"bindings": {"source": "log"}}))
        self.valid()
        for content in ["[bad", '{"a": 1, "a": 2}', '{"x": NaN}',
                        '{"bindings":{"source":{"permissions":["write"]}}}']:
            self.write("deployments/example.json", content)
            self.assertTrue(self.check().errors)
        self.write("deployments/execution.json", "{}")
        self.assertIn("execution.json", str(self.check().errors))
        self.skill["allowed-tools"] = "shell"
        self.invalid("allowed-tools")

    def test_read_only_cli(self):
        self.write("scripts/example.py", "raise RuntimeError('Never execute this')")
        for expected in (0, 1):
            if expected:
                self.write("manifest.json", "{}")
            before = self.snapshot()
            run = subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("validate_work.py")),
                                  str(self.root)], capture_output=True, text=True)
            self.assertEqual(run.returncode, expected, run.stderr + run.stdout)
            self.assertEqual(before, self.snapshot())

    def test_outside_link(self):
        outside = self.root.parent / "private"
        outside.write_text("outside")
        (self.root / "references").mkdir()
        (self.root / "references" / "private").symlink_to(outside)
        self.assertTrue(self.check("references/private").errors)


if __name__ == "__main__":
    unittest.main()
