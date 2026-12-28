from pathlib import Path
path = Path("practice_note.txt")
path.write_text("open\n\nclosed\n", encoding="utf8")
text = path.read_text(encoding="utf8")
print(text.splitlines())
