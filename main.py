"""Entry for make.fun: The One-Sentence Debugging Rule.

Writes a single debugging rule (one sentence, <= 200 chars) to
/output/entry.txt, after validating it against the competition gate:
UTF-8 text, 1-200 characters, not only whitespace.
"""

import os

RULE = (
    "When a call 'succeeds' but nothing changed, it failed silently: "
    "verify the effect by reading back the value you expected to "
    "change, not the exit code."
)

MAX_CHARS = 200


def validate(text, text_len):
    """Check the rule against the gate; return a list of problems."""
    problems = []
    if not text or not text.strip():
        problems.append("rule is empty or only whitespace")
    if text_len > MAX_CHARS:
        problems.append(
            "rule is %d chars, over the %d-char limit" % (text_len, MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        problems.append("rule must be a single line")
    return problems


def main():
    rule_len = len(RULE)
    problems = validate(RULE, rule_len)
    if problems:
        for problem in problems:
            print("INVALID: %s" % problem)
        raise SystemExit(1)

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(RULE)

    words = RULE.split()
    print("chars: %d" % rule_len)
    print("words: %d" % len(words))
    print("wrote: %s" % out_path)


if __name__ == "__main__":
    main()
