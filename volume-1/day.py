"""A daily guide. Does not execute a learner's own code."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

home = Path(__file__).resolve().parent
plan = json.loads((home / "schedule.json").read_text(encoding="utf8"))
p = argparse.ArgumentParser()
p.add_argument("day", type=int)
p.add_argument("--run", action="store_true", help="Run the supplied example")
p.add_argument("--answer", action="store_true", help="Show the worked solution")
a = p.parse_args()
if not 1 <= a.day <= len(plan):
    p.error("Choose a day from 1 through 365.")
row = plan[a.day-1]
print("Day", a.day, "|", row["lesson"], "|", row["task"])
print(row["instructions"])
print("Reading:", row["page"])
print("File:", row["path"])
if a.answer:
    print((home / row["key"]).read_text(encoding="utf8"))
    print("Reference output")
    print(row["result"])
if a.run:
    print("Running supplied file:", row["path"], flush=True)
    subprocess.run([sys.executable, str(home / row["path"])], check=True)
