# Six Years in the Internet Corner: the Wi-Fi router confesses, first
# person, why it dies at the worst moment every night.
import os

here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "line.txt"), encoding="utf-8") as f:
    line = f.read().strip()

assert "\n" not in line, "exactly one line"
assert line.startswith("I die during the finale"), "the router speaks for itself"
assert "internet corner" in line, "the grudge has an address"
assert 1 <= len(line) <= 280, "inside the gate's character limit"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line + "\n")

print(line)
