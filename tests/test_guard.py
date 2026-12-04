"""Tests for the keys guard (tutor/.claude/hooks/keys_guard.py).

Each test runs the guard the way Claude Code does: as a subprocess with the PreToolUse hook input as JSON
on stdin. Exit 0 lets the call through; exit 2 blocks it and prints a line starting "keys guard:" on stderr.
They cover each tool, the allowed agents, the many ways of writing a path to keys/, the reads that must
still work, and what the guard does with input it cannot read. None of them calls Claude.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

GUARD = Path(__file__).resolve().parent.parent / "tutor" / ".claude" / "hooks" / "keys_guard.py"


def run_guard(payload=None, *, raw: str | None = None):
    text = raw if raw is not None else json.dumps(payload)
    proc = subprocess.run([sys.executable, str(GUARD)], input=text, capture_output=True, text=True, timeout=30)
    return proc.returncode, proc.stderr


class GuardTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.ws = str(Path(cls.tmp.name).resolve() / "ws")
        for folder in ("keys", "quizzes", "lessons", "drafts", "learning-records"):
            (Path(cls.ws) / folder).mkdir(parents=True)
        (Path(cls.ws) / "keys" / "0001.json").write_text("{}")
        (Path(cls.ws) / "MISSION.md").write_text("m")

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def call(self, tool, agent=None, **tool_input):
        payload = {"tool_name": tool, "tool_input": tool_input, "cwd": self.ws}
        if agent:
            payload.update(agent_type=agent, agent_id="a1")
        return run_guard(payload)

    def assertBlocked(self, tool, agent=None, **tool_input):
        code, err = self.call(tool, agent, **tool_input)
        self.assertEqual(code, 2, f"{tool} {tool_input} should be blocked")
        self.assertTrue(err.startswith("keys guard:"), err)

    def assertAllowed(self, tool, agent=None, **tool_input):
        code, err = self.call(tool, agent, **tool_input)
        self.assertEqual(code, 0, f"{tool} {tool_input} should be allowed: {err}")

    # the cases the guide lists
    def test_main_read_of_a_key_is_blocked(self):
        self.assertBlocked("Read", file_path=f"{self.ws}/keys/0001.json")

    def test_main_grep_in_keys_is_blocked(self):
        self.assertBlocked("Grep", pattern="answer", path=f"{self.ws}/keys")

    def test_main_glob_in_keys_is_blocked(self):
        self.assertBlocked("Glob", pattern="keys/*.json")

    def test_main_bash_cat_of_a_key_is_blocked(self):
        self.assertBlocked("Bash", command="cat keys/0001.json")

    def test_main_powershell_of_a_key_is_blocked(self):
        self.assertBlocked("PowerShell", command="Get-Content keys\\0001.json")

    def test_the_grader_may_read_keys_with_every_tool(self):
        for tool, tin in (("Read", {"file_path": f"{self.ws}/keys/0001.json"}), ("Grep", {"pattern": "a", "path": "keys"}),
                          ("Glob", {"pattern": "keys/*"}), ("Bash", {"command": "cat keys/0001.json"}),
                          ("PowerShell", {"command": "Get-Content keys\\0001.json"})):
            self.assertAllowed(tool, "grader", **tin)

    def test_the_grade_reviewer_may_read_keys(self):
        self.assertAllowed("Read", "grade-reviewer", file_path="keys/0001.json")

    def test_other_subagents_are_blocked(self):
        for agent in ("lesson-planner", "quiz-reviewer", "lesson-writer", "Explore", "grader-extra"):
            self.assertBlocked("Read", agent, file_path="keys/0001.json")

    def test_reads_that_must_still_work(self):
        self.assertAllowed("Read", file_path=f"{self.ws}/quizzes/0001.json")
        self.assertAllowed("Read", file_path=f"{self.ws}/MISSION.md")
        self.assertAllowed("Read", file_path="drafts/0002-key-pass1.json")
        self.assertAllowed("Read", file_path="monkeys/x.md")
        self.assertAllowed("Read", file_path="lessons/keys-notes.md")
        self.assertAllowed("Read", file_path="learning-records/keystone.md")
        self.assertAllowed("Read", file_path="/etc/hostname")
        self.assertAllowed("Bash", command="ls lessons")
        self.assertAllowed("Bash", command="ls -lart")
        self.assertAllowed("Bash", command="cp drafts/a.html drafts/b.html")
        self.assertAllowed("Bash", command="grep -rn answer lessons")
        self.assertAllowed("Bash", command="cat quizzes/0001.json learning-records/0001-x.md")
        self.assertAllowed("Grep", pattern="x", path="lessons")
        self.assertAllowed("Grep", pattern="x", path=".", glob="lessons/**")
        self.assertAllowed("Glob", pattern="lessons/*.html")
        self.assertAllowed("PowerShell", command="Get-Content quizzes\\0001.json")

    # the many ways of writing a path to keys/
    def test_ways_of_writing_a_path(self):
        for path in ("keys/0001.json", "./keys/0001.json", f"{self.ws}/keys/0001.json", "keys\\0001.json",
                     "lessons/../keys/0001.json", "KEYS/0001.json", f"{self.ws}\\keys\\0001.json", "keys"):
            self.assertBlocked("Read", file_path=path)

    def test_a_glob_that_names_keys_is_blocked(self):
        for pattern in ("keys/*", "keys/*.json", "./keys/*", f"{self.ws}/keys/*", "KEYS/**", "lessons/../keys/*"):
            self.assertBlocked("Glob", pattern=pattern)
        self.assertBlocked("Glob", pattern="*", path="keys")
        self.assertBlocked("Glob", pattern="*.json", path=f"{self.ws}/keys")
        self.assertBlocked("Glob", pattern="keys/*", path=".")

    def test_a_glob_only_lists_names_so_a_wildcard_is_let_through(self):
        for pattern in ("**/*", "**/*.json", "k*/0001.json", "*/0001.json", "ke?s/*", "lessons/*.html", "*.md"):
            self.assertAllowed("Glob", pattern=pattern)
        self.assertAllowed("Glob", pattern="*", path="lessons")

    def test_a_glob_never_widens_what_other_tools_may_read(self):
        # the same wildcard spellings stay blocked for a Read, a Grep and the shell
        self.assertBlocked("Read", file_path="k*/0001.json")
        self.assertBlocked("Grep", pattern="answer", path="k*")
        self.assertBlocked("Bash", command="cat k*/0001.json")
        self.assertBlocked("Bash", command="ls k*")

    def test_grep_over_a_folder_that_contains_keys(self):
        self.assertBlocked("Grep", pattern="answer")
        self.assertBlocked("Grep", pattern="answer", path=".")
        self.assertBlocked("Grep", pattern="answer", path=self.ws)
        self.assertBlocked("Grep", pattern="answer", path=".", glob="**/*.json")
        self.assertBlocked("Grep", pattern="answer", glob="keys/*")

    def test_shell_ways_in(self):
        for command in ("cat ./keys/0001.json", "cat k*/0001.json", "cat */0001.json", "cd keys && cat 0001.json", "ls keys",
                        "head -c 200 keys/0001.json", "cat < keys/0001.json", "echo $(cat keys/0001.json)",
                        "python3 -c \"print(open('keys/0001.json').read())\"", "cat \"keys/0001.json\"",
                        "grep -r answer .", "grep -rn answer", "find . -name '*.json'", "ls -R", "rg answer", "tree",
                        "cat keys\\0001.json", f"cat {self.ws}/keys/0001.json", "cat lessons/../keys/0001.json",
                        "cp -r . /tmp/copy", "cp -r keys /tmp/k"):
            self.assertBlocked("Bash", command=command)

    def test_powershell_ways_in(self):
        for command in ("Get-Content .\\keys\\0001.json", "gc keys/0001.json", "Get-ChildItem -Recurse",
                        "Get-ChildItem keys", "Select-String answer keys\\*"):
            self.assertBlocked("PowerShell", command=command)

    # what the guard does when it cannot read its input
    def test_unreadable_input_is_blocked(self):
        for raw in ("", "not json", "[1, 2]", "null"):
            code, err = run_guard(raw=raw)
            self.assertEqual(code, 2, raw)
            self.assertTrue(err.startswith("keys guard:"), err)

    def test_a_call_with_no_tool_input_is_judged_not_crashed(self):
        code, _ = run_guard({"tool_name": "Read"})
        self.assertEqual(code, 0)
        code, _ = run_guard({"tool_name": "Bash", "tool_input": None, "cwd": self.ws})
        self.assertEqual(code, 0)

    def test_a_tool_the_hook_does_not_match_is_not_judged(self):
        self.assertAllowed("Write", file_path="keys/0002.json", content="{}")

    def test_the_message_says_what_to_do_instead(self):
        _, err = self.call("Read", file_path="keys/0001.json")
        self.assertIn("quiz", err)
        self.assertIn("submission", err)


if __name__ == "__main__":
    unittest.main()
