import os

LINE = "I swear I heard you - dream-me already showered, caught the 7:10 and got promoted, so five more minutes; I am not doing today twice."

assert LINE.isascii()
assert 1 <= len(LINE) <= 155

out_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="ascii") as f:
    f.write(LINE)
