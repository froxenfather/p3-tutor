import json
import subprocess
import sys
import unittest
from pathlib import Path

GUARD = Path(__file__).resolve().parents[1] / "tutor" / ".claude" / "hooks" / "keys_guard.py"


def run(tool, args, agent=None, raw=None):
    data = {"tool_name": tool, "tool_input": args}
    if agent:
        data["agent_type"] = agent
    return subprocess.run([sys.executable, str(GUARD)], input=raw or json.dumps(data),
                          text=True, capture_output=True).returncode


class GuardTest(unittest.TestCase):
    def test_main_conversation_blocked(self):
        for tool, args in [
            ("Read", {"file_path": "keys/0001.json"}),
            ("Read", {"file_path": r"C:\w\keys\0001.json"}),
            ("Edit", {"file_path": "./keys/0001.json"}),
            ("Grep", {"pattern": "answer", "path": "keys"}),
            ("Grep", {"pattern": "answer"}),
            ("Glob", {"pattern": "keys/*.json"}),
            ("Bash", {"command": "cat keys/0001.json"}),
            ("PowerShell", {"command": "Get-Content keys/0001.json"}),
        ]:
            with self.subTest(tool=tool, args=args):
                self.assertEqual(run(tool, args), 2)

    def test_other_subagent_blocked(self):
        self.assertEqual(run("Read", {"file_path": "keys/0001.json"}, "quiz-reviewer"), 2)

    def test_grader_allowed(self):
        self.assertEqual(run("Read", {"file_path": "keys/0001.json"}, "grader"), 0)

    def test_other_reads_work(self):
        for tool, args in [
            ("Read", {"file_path": "quizzes/0001.json"}),
            ("Read", {"file_path": "drafts/key-0001.json"}),
            ("Grep", {"pattern": "x", "path": "lessons"}),
            ("Glob", {"pattern": "lessons/*.html"}),
            ("Bash", {"command": "ls lessons"}),
        ]:
            with self.subTest(tool=tool, args=args):
                self.assertEqual(run(tool, args), 0)

    def test_unreadable_input_blocked(self):
        self.assertEqual(run("Read", {}, raw="not json"), 2)


if __name__ == "__main__":
    unittest.main()
