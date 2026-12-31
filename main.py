# Joke: the bus blames a sneeze and misreads the wave as exercise.
# The frozen-peas detail keeps the excuse petty and everyday.
import os
SENTENCE = "Sorry, I did see you waving — my driver was mid-sneeze with his eyes shut, and I genuinely thought you were doing tai chi with a bag of frozen peas."
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
print(SENTENCE)
try:
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f: f.write(SENTENCE + "\n")
except OSError: pass
