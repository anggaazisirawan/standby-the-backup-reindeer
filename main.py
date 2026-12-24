"""Name the reindeer who only flies when Rudolph calls in sick.

The joke needs three beats in one breath: a name that is itself
the job description, proof he has waited a very long time, and
one small visual detail that says nobody expected tonight.
"""

import os

NAME = "Standby"
ROLE = "Santa's backup reindeer"
WAIT = "napping in the spare harness since 1998"
DETAIL = "antlers still wrapped in plastic"


def build_line():
    line = f"{NAME}, {ROLE}: {WAIT}, {DETAIL}."
    assert 1 <= len(line) <= 160, len(line)
    assert "backup reindeer" in line
    assert "\n" not in line
    return line


def main():
    line = build_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"backup reindeer named in {len(line)} chars")


if __name__ == "__main__":
    main()
