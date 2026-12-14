#!/usr/bin/env python3
"""Check the skill docs against rules that can be checked mechanically.

Catches banned words outside the list that defines them, em-dash overuse,
and capitalised words after a colon. Editing quality still needs eval.md.
Usage: python3 scripts/lint_docs.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "no-ai-slop" / "SKILL.md"
EVAL = ROOT / "skills" / "no-ai-slop" / "eval.md"
README = ROOT / "README.md"
DOCS = (README, SKILL, EVAL)
EM_DASH_BUDGET = {README.name: 0, SKILL.name: 2, EVAL.name: 2}
DEFINITION_PREFIXES = ("Banned outright:", "Banned in the AI sense", "Replace an AI-sense use")


def lines_of(path):
    return list(enumerate(path.read_text(encoding="utf-8").splitlines(), 1))


def banned_outright():
    text = SKILL.read_text(encoding="utf-8")
    match = re.search(r"Banned outright:\s*(.+?)\.\s*$", text, re.M)
    if not match:
        raise SystemExit("lint: banned-outright list not found in SKILL.md")
    words = []
    for chunk in match.group(1).split(","):
        words.extend(w.strip() for w in chunk.split(" and ") if w.strip())
    return [w for w in words if w]


def check_banned(fail):
    pattern = re.compile(r"\b(" + "|".join(re.escape(w) for w in banned_outright()) + r")\b",
                         re.IGNORECASE)
    for path in DOCS:
        for number, line in lines_of(path):
            if line.lstrip().startswith(DEFINITION_PREFIXES):
                continue
            for hit in pattern.findall(line):
                fail(f"{path.name}:{number}: banned word '{hit}' outside the definition list")


def check_em_dashes(fail):
    for path in DOCS:
        count = path.read_text(encoding="utf-8").count("—")
        budget = EM_DASH_BUDGET[path.name]
        if count > budget:
            fail(f"{path.name}: {count} em dashes, budget is {budget}")


def check_colon_case(fail):
    ok_after = re.compile(r"^(I|AI|GitHub|ChatGPT|Claude|Codex|MIT|SKILL)\b")
    for path in DOCS:
        raw = path.read_text(encoding="utf-8").splitlines()
        start = 0
        if raw and raw[0].strip() == "---":
            for index in range(1, len(raw)):
                if raw[index].strip() == "---":
                    start = index + 1
                    break
        for number, line in list(enumerate(raw, 1))[start:]:
            stripped = line.lstrip()
            if stripped.startswith(("http", "|", "```")):
                continue
            for match in re.finditer(r":\s+([A-Z][a-z]+)", line):
                if ok_after.match(match.group(1)):
                    continue
                if re.search(r"\b(question|questions|ask|asks|prompt|quote|quotes|example|examples)\s*$",
                             line[:match.start()], re.IGNORECASE):
                    continue
                if match.end() < len(line) and line[match.end()] == '"':
                    continue
                fail(f"{path.name}:{number}: capitalised '{match.group(1)}' after a colon")


def main():
    failures = []

    def fail(message):
        failures.append(message)

    check_banned(fail)
    check_em_dashes(fail)
    check_colon_case(fail)
    for message in failures:
        print(message)
    if failures:
        print(f"lint: {len(failures)} failure(s)")
        return 1
    print("lint: clean")
    return 0


if __name__ == "__main__":
    sys.exit(main())
