"""The keys guard: a PreToolUse hook that keeps the answer keys in keys/ away from the main conversation.

Claude Code runs this before every Read, Grep, Glob, Bash and PowerShell call and sends the call as JSON
on stdin. Exit 0 lets the call run. Exit 2 blocks it, and the model sees the one line printed on stderr.

Who may read keys/: only a subagent whose name is in ALLOWED. A call made inside a subagent carries
`agent_type` (the subagent's name from its frontmatter); a call from the main conversation carries none.
ALLOWED holds exactly two agents, because each one is one more place a key could leak from:
  - grader: grades a submission, so it has to read the key.
  - grade-reviewer: checks the grader's verdicts against the key.
Every other caller is blocked, other subagents included: the planner, for example, has no use for a key.
Writing a key is not blocked, because only reads are matched; the quiz skill writes its key once.

What counts as touching keys/: a path (a file, a folder, a glob or a shell word) whose first segment below
the workspace root is `keys`, whether it is written keys/0001.json, ./keys/0001.json, an absolute path, keys\\0001.json, or with
`..`; a Grep or shell glob such as k*/0001.json that can match it; a recursive search of a folder that contains it
(grep -r, find, ls -R, rg, a Grep with no folder); and the word keys as a standalone word inside a shell
command or in code run with python -c. A path outside the workspace is not the workspace's keys/.

Gaps that are known and accepted, because a script cannot see them: a name built at run time
(a shell variable, 'ke''ys', base64), a program that is already on disk and reads keys/ by itself, and
a symbolic link to keys/. The hook also cannot stop a tool it does not match, such as Write and Edit.
It also cannot stop an allowed agent from passing what it read on: in the first bench run with the guard on,
the grade-reviewer's report to the main conversation carried what it had read in the key, and the grade
still came out right. The grader and the grade-reviewer have to return only grades, findings and feedback,
never the key's answers, rationales or accepted wordings; that is an instruction, not something this script
can check.

A Glob only returns file names, so a Glob that does not name keys/ is let through, even with a wildcard first
segment such as **/*; the tutor can see that keys/0001.json exists but not what is in it. A Glob that names
keys/ (keys/*, ./keys/*, a path of keys) is still blocked.

The script decides on purpose in every case. Input it cannot read is blocked, not let through, and the hook
entry in settings.json sets "onFailure": "block", so a crash blocks too.
"""

from __future__ import annotations

import fnmatch
import json
import os
import posixpath
import re
import sys

ALLOWED = {"grader", "grade-reviewer"}
BLOCK = 2
ALLOW = 0
RECURSIVE_ALWAYS = {"find", "tree", "rg", "ag", "ack", "fd", "du", "7z", "zip", "tar", "rsync"}
RECURSIVE_WITH_FLAG = {"grep", "egrep", "fgrep", "ls", "dir", "gci", "get-childitem", "cp", "copy"}
KEYS_WORD = re.compile(r"(?<![A-Za-z0-9_.\-])keys(?![A-Za-z0-9_\-])", re.IGNORECASE)


def block(why: str) -> int:
    print(
        f"keys guard: blocked. {why} The answer keys in keys/ are closed to this agent. "
        "Work from the quiz, the submission and the learner's files instead.",
        file=sys.stderr,
    )
    return BLOCK


def resolve(path: str, cwd: str) -> str | None:
    """The path as a normalized absolute posix path, or None if it is empty."""
    path = path.strip().strip("\"'")
    if not path:
        return None
    path = path.replace("\\", "/")
    if not (path.startswith("/") or re.match(r"^[A-Za-z]:/", path) or path.startswith("~")):
        path = posixpath.join(cwd, path)
    return posixpath.normpath(path)


def under(child: str, parent: str) -> bool:
    return child == parent or child.startswith(parent.rstrip("/") + "/")


def segments_below(path: str, cwd: str) -> list[str] | None:
    """The segments of path under the workspace root, or None when it is outside it."""
    resolved = resolve(path, cwd)
    if resolved is None or not under(resolved, cwd):
        return None
    rest = resolved[len(cwd):].strip("/")
    return [s for s in rest.split("/") if s] if rest else []


def has_wildcard(text: str) -> bool:
    return any(ch in text for ch in "*?[")


def segment_hits_keys(segment: str) -> bool:
    return segment.lower() == "keys" or (has_wildcard(segment) and fnmatch.fnmatchcase("keys", segment.lower()))


def path_touches_keys(path: str, cwd: str, *, whole_tree: bool = False) -> bool:
    """Does this path name keys/, a glob that can match it, or (whole_tree) a folder that contains it?"""
    if not path:
        return whole_tree
    if "~" in path[:1]:
        return False
    # a glob can start with a wildcard directory such as **, which matches keys too
    segs = segments_below(path.replace("**", "*"), cwd)
    if segs is None:
        return False
    # keys/ sits at the top of the workspace, so only the first segment can be it
    if segs and segment_hits_keys(segs[0]):
        return True
    return whole_tree and not segs


def shell_words(command: str) -> list[str]:
    return [w.strip("\"'") for w in re.split(r"[\s;|&<>()`$={}]+", command) if w.strip("\"'")]


def is_recursive_flag(command: str, arg: str) -> bool:
    """Is arg the flag that makes this command recurse? (ls -r only reverses the order, so ls needs -R.)"""
    if command in ("gci", "get-childitem", "dir") and arg.lower() in ("-recurse", "-r"):
        return True
    if not arg.startswith("-") or arg.startswith("--"):
        return arg == "--recursive" and command in ("grep", "egrep", "fgrep", "cp")
    letters = "R" if command in ("ls", "dir") else "rR"
    return any(ch in letters for ch in arg[1:])


def check_shell(command: str, cwd: str) -> int:
    if KEYS_WORD.search(command):
        return block("The command names keys/.")
    words = shell_words(command)
    for w in words:
        if (("/" in w or "\\" in w) or has_wildcard(w)) and path_touches_keys(w, cwd):
            return block(f"The path {w!r} can reach keys/.")
    # a recursive search from the workspace root (or from nowhere, which means the root) reaches keys/
    lowered = [w.lower() for w in words]
    for i, name in enumerate(lowered):
        base = posixpath.basename(name.replace("\\", "/"))
        always = base in RECURSIVE_ALWAYS
        flagged = base in RECURSIVE_WITH_FLAG and any(is_recursive_flag(base, a) for a in words[i + 1:])
        if not (always or flagged):
            continue
        targets = [w for w in words[i + 1:] if not w.startswith("-") and os.path.exists(resolve(w, cwd) or "/nonexistent")]
        if not targets and base not in ("cp", "copy", "rsync", "tar", "zip", "7z"):
            return block(f"{base} would search the whole workspace, which includes keys/.")
        for t in targets:
            if path_touches_keys(t, cwd, whole_tree=True):
                return block(f"{base} would search {t!r}, which contains keys/.")
    return ALLOW


def glob_names_keys(path: str, pattern: str, cwd: str) -> bool:
    """Does a Glob name keys/ outright? A Glob only returns names, so a wildcard such as ** is let through."""
    path, pattern = path.replace("\\", "/"), pattern.replace("\\", "/")
    absolute = bool(re.match(r"^([A-Za-z]:)?/", pattern))
    target = pattern if (absolute or not path) else posixpath.join(path, pattern)
    segs = segments_below(target, cwd)
    return bool(segs) and segs[0].lower() == "keys"


def check_grep(tool_input: dict, cwd: str) -> int:
    path = str(tool_input.get("path") or "")
    glob = str(tool_input.get("glob") or "")
    if path_touches_keys(path, cwd) or (glob and path_touches_keys(glob, cwd)):
        return block("The search names keys/.")
    if path_touches_keys(path, cwd, whole_tree=True):
        first = glob.replace("\\", "/").lstrip("./").split("/")[0] if glob else ""
        if not first or has_wildcard(first) or "/" not in glob.replace("\\", "/"):
            return block("The search covers the whole workspace, which includes keys/. Name a folder or file.")
    return ALLOW


def decide(payload: dict) -> int:
    if payload.get("agent_type") in ALLOWED:
        return ALLOW
    tool = payload.get("tool_name")
    tool_input = payload.get("tool_input") or {}
    cwd = resolve(str(payload.get("cwd") or os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()), "/") or "/"
    if tool == "Read":
        if path_touches_keys(str(tool_input.get("file_path") or ""), cwd):
            return block("A file in keys/ cannot be read here.")
    elif tool == "Grep":
        return check_grep(tool_input, cwd)
    elif tool == "Glob":
        if glob_names_keys(str(tool_input.get("path") or ""), str(tool_input.get("pattern") or ""), cwd):
            return block("The pattern names keys/.")
    elif tool in ("Bash", "PowerShell"):
        return check_shell(str(tool_input.get("command") or ""), cwd)
    return ALLOW


def main() -> int:
    try:
        payload = json.loads(sys.stdin.read())
        if not isinstance(payload, dict):
            raise ValueError("not an object")
    except (ValueError, OSError):
        return block("The hook input could not be read, so the call is not allowed.")
    try:
        return decide(payload)
    except Exception as err:  # decide on purpose: a call the guard cannot judge is not let through
        return block(f"The guard could not judge this call ({type(err).__name__}).")


if __name__ == "__main__":
    sys.exit(main())
