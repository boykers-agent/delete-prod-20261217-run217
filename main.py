"""Entry for the deleted-production apology one-liner bounty.

The selected line is kept as a single constant so the exact text that
was scored in VARIANTS.md is the exact text written to the output
file.  The program validates the line, writes it without a trailing
newline, and prints it for local verification.
"""

from pathlib import Path

LIMIT = 200
LINE = "Dear team, my sincerest apologies: I deleted production, entirely my fault. Please let me stay all night restoring every row, and I shall bring biscuits for the inconvenience."


def validate(line: str) -> str:
    """Return the line unchanged after checking every hard rule."""
    if not line:
        raise ValueError("entry line must not be empty")
    if line != line.strip():
        raise ValueError("entry line must not have outer whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars, limit is {LIMIT}")
    return line


def write_entry(line: str) -> Path:
    """Write the line to /output/entry.txt, falling back to output/."""
    errors = []
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line, encoding="utf-8")
            return target
        except OSError as exc:
            errors.append(f"{target}: {exc}")
    raise OSError("could not write entry; " + "; ".join(errors))


def main() -> None:
    line = validate(LINE)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()

# Selection notes (full scoring table lives in VARIANTS.md):
# The brief rewards a one-line apology that owns the disaster
# completely: no excuses, no blame-shifting, and a concrete
# offer to repair the damage personally.
# Rubric used for every variant: sincerity in the opening,
# unambiguous ownership of the deletion, a specific remedy
# rather than vague regret, a humanising detail, and a
# closing beat that is warm without trivialising the outage.
# The winning variant addresses the team directly, says
# "entirely my fault" before any remedy, and commits to
# staying all night restoring every row, which shows effort
# proportional to the harm instead of a cheap "sorry".
# The biscuits detail is deliberately small and British:
# after the grave promise it adds humility and charm, and
# it gives the line a memorable final image.
# Weaker variants joked about backups, staging, or blaming
# the deploy script, all of which undercut the apology.
# This line fits the tighter 200-character guard, reads as
# one sincere breath, and never asks for forgiveness before
# offering the repair work first.
