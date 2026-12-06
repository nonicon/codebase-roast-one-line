"""One Line, No Mercy: Roast Your Codebase.

Writes a single brutally honest, funny roast line about a messy codebase
to /output/entry.txt. The line names one specific, instantly recognisable
flaw -- a TODO comment left in production since 2019 -- and lands the joke
in a single sentence.

Standard library only. Deterministic: the output never changes between runs.
The output directory is treated as a mount point: only its contents are
cleaned, never the directory itself.
"""

import os
import shutil

ROAST = (
    "That solitary TODO comment from 2019 has finally earned "
    "squatters' rights in our production codebase."
)

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def clean_output_dir(path):
    """Remove the contents of the output directory, never the directory."""
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.remove(target)


def main():
    line = ROAST.strip()
    if not (1 <= len(line) <= 180):
        raise ValueError("Roast line must be 1-180 characters, got %d" % len(line))
    if not line.strip():
        raise ValueError("Roast line must not be only whitespace")
    line.encode("utf-8")  # Fail fast if the line is not valid UTF-8.
    clean_output_dir(OUTPUT_DIR)
    entry_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
