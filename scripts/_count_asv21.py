from collections import Counter
from pathlib import Path

path = Path(r"e:\minhbh\HCMUT\projects\252-internship-1\results\asvspoof21\trial_metadata.txt")

eval_rows = []
with open(path, "r", encoding="utf-8") as f:
    for line in f:
        parts = line.strip().split()
        if len(parts) < 8:
            continue
        if parts[7] == "eval":
            eval_rows.append(parts)

print("eval rows:", len(eval_rows))

# breakdown of eval rows by other fields
codec = Counter(r[2] for r in eval_rows)
source = Counter(r[3] for r in eval_rows)
trim = Counter(r[6] for r in eval_rows)
label = Counter(r[5] for r in eval_rows)
print("codec:", dict(codec))
print("source:", dict(source))
print("trim:", dict(trim))
print("label:", dict(label))

# 458868 target
TARGET = 458868
print()
print("target:", TARGET, "diff:", len(eval_rows) - TARGET)

# try trim==notrim filter
notrim = [r for r in eval_rows if r[6] == "notrim"]
print("eval & trim=notrim:", len(notrim))

# try source==asvspoof
asv = [r for r in eval_rows if r[3] == "asvspoof"]
print("eval & source=asvspoof:", len(asv))

# combination
both = [r for r in eval_rows if r[6] == "notrim" and r[3] == "asvspoof"]
print("eval & notrim & asvspoof:", len(both))
