import os

TEXT = "The bug never reproduced in staging, so I added a log line to production to catch it, and the log line turned out to be the bug."

# The gate requires exactly one sentence of 1-200 characters: fail loudly
# rather than write an entry the scorer would refuse.
assert 1 <= len(TEXT) <= 200, "entry must be 1-200 characters"
assert TEXT.count(".") == 1 and TEXT.endswith("."), "entry must be exactly one sentence"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
