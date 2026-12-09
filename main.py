import os

TEXT = (
    "When a fix changes nothing, stop debugging logic: print a unique "
    "build marker to prove the edited code, config, and data are what "
    "is actually running."
)

out = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
