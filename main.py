"""The excuse blurted out one second after wiping production.

Writes a single panicked-funny line — a developer's excuse for deleting
the production database — to entry.txt for the make.fun bounty
"The Excuse You Blurt Out After Wiping Production".
"""

import os

ENTRY = "I only ran it on staging! ...So why does staging have 40 million users, live payments, and my job?"

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
