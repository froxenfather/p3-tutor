"""PreToolUse guard: only the grader subagent may reach keys/. Exit 2 blocks."""
import json
import re
import sys

ALLOWED = {"grader"}
# "keys" as a path component or word, such as keys/x or "cat keys".
KEYS = re.compile(r"(?<![A-Za-z0-9_-])keys(?![A-Za-z0-9_-])", re.IGNORECASE)


def block(why):
    print(f"Blocked: {why}. Answer keys are for the grader subagent only; "
          "start the grader to grade.", file=sys.stderr)
    sys.exit(2)


def main():
    try:
        data = json.load(sys.stdin)
        tool = data["tool_name"]
        args = data["tool_input"]
        if data.get("agent_type") in ALLOWED:
            return
        if tool in ("Read", "Edit"):
            fields = [args.get("file_path", "")]
        elif tool == "Grep":
            if args.get("path", "") in ("", ".", "./"):
                block("a Grep needs a folder path, or it would search keys/")
            fields = [args.get("path", ""), args.get("glob", "")]
        elif tool == "Glob":
            fields = [args.get("path", ""), args.get("pattern", "")]
        elif tool in ("Bash", "PowerShell"):
            fields = [args.get("command", "")]
        else:
            return
        if any(KEYS.search(str(field)) for field in fields):
            block(f"{tool} would reach keys/")
    except Exception:
        block("the guard could not read this tool call")


main()
