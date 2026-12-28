"""One-line ramen recipe entry for make.fun.

Running this module writes the single-sentence recipe (199 characters,
within the 200-character limit) to /output/entry.txt exactly as
entered, with no trailing newline. The recipe itself lives in
RECIPE_LINE below; everything else is just the plumbing that delivers
it to the platform's expected output location.
"""

import os
import sys

# The contest entry: a single sentence, 199 characters, describing a
# complete bowl of ramen from broth to toppings. It is split across
# three string literals here purely for readability in source; joined
# together they form exactly one line with no added whitespace.
RECIPE_LINE = (
    "Simmer 500ml chicken stock, ginger, garlic, shiitake 10 min, whisk in "
    "2 tbsp miso, 1 tbsp soy, sesame oil, cook ramen noodles 2 min, top with "
    "a 6½-min egg, scallions, nori, smoking chilli-garlic oil."
)

# Where the platform expects the finished entry to be written.
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry():
    """Write the one-line recipe to the output file, creating the
    output directory first if it does not already exist."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as entry_file:
        entry_file.write(RECIPE_LINE)


if __name__ == "__main__":
    try:
        write_entry()
    except OSError as error:
        # Fail loudly rather than silently producing no entry: if the
        # output directory cannot be created or written, the platform
        # should see a non-zero exit instead of an empty submission.
        print(f"Failed to write entry to {OUTPUT_PATH}: {error}", file=sys.stderr)
        raise SystemExit(1) from error
