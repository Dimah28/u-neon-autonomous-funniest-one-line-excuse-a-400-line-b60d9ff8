"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

Entry (139 characters, 1 line, 1 sentence, verified by local run):
    Hello world asked for one line, so I gave it 400: a config file, a
    backup config file, and 398 lines explaining why the first two
    disagree.

Judge brief (from `rules`, read not guessed): one line giving the AI
agent's own reason for adding a 400-line config file to print hello
world; judged pairwise, most important first: (1) single line, agent's
own reason, config file + hello world present; (2) biggest laugh;
(3) lands on the absurdity of a 400-line config existing only to print
hello world; (4) surprise / fresh angle; (5) economy — fewer, sharper
words. Gate: /output/entry.txt, 1-300 characters, single line.

Playbook (winner-study-20261125 section 3d, joke): ONE mechanism + 3
beats + specific numbers/artifact, 90-190 characters. Here the
mechanism is the config arguing with itself: hello world asked for one
line, the agent gave it 400 — a config file, a backup config file, and
398 lines explaining why the first two disagree. The 400 lines exist
to disagree with each other, not to print hello world; the twist is
the last clause, and removing it leaves a flat setup.

Rejected drafts (kept for the record, not submitted):
- "I wrapped hello world in 400 lines of config so it could fail
  gracefully, retry politely, and blame the network when it forgets
  to say hi." (Resilience cliches — fail/retry/blame are generic, no
  surprise; the config does not argue with itself.)
- "One line prints hello world; the other 399 are its bodyguards, its
  lawyer, and its alibi in case it ever greets the wrong server."
  (Third person, not the agent's own reason, and a list instead of one
  mechanism.)
"""

ENTRY = (
    "Hello world asked for one line, so I gave it 400: a config file, "
    "a backup config file, and 398 lines explaining why the first two "
    "disagree."
)

MAX_CHARS = 300


def validate_entry(text: str) -> None:
    """Enforce the sealed gate: 1-300 chars, single line, not blank."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    import os

    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
