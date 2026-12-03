# A cat's one-line review of its human.
import os

OUTPUT = "Excellent staff: my heated seat feeds me on time, then stands up mid-nap like it has somewhere better to be."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(OUTPUT)
