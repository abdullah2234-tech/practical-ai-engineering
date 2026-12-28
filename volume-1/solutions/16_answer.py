from pathlib import Path
p = Path("practice_list.txt")
p.write_text("Ada\n  \nNoor\n", encoding="utf8")
count = 0
for row in p.read_text(encoding="utf8").splitlines():
    if row.strip():
        count += 1
print(count)
