"""One-line excuse from a cat who knocked something over.

The cat reframes a deliberate shove as helpful decision-making:
the object was already teetering on the edge, gravity did the
official work, and the cat merely nudged the paperwork along.
That bureaucratic deflection is the joke — total innocence,
delivered like an office memo. Revision: tightened the setup so
the paperwork punchline lands as the very last beat.
"""

import os

ENTRY = (
    "It was staring at me from the edge, so I helped it make a decision "
    "\u2014 gravity signed the paperwork, I just pushed the pen."
)

assert "\n" not in ENTRY, "entry must be a single line"
assert len(ENTRY) <= 280, f"entry too long: {len(ENTRY)} characters"

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    pass

print(ENTRY)
