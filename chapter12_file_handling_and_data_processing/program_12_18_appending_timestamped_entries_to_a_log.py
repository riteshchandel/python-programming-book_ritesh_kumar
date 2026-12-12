from datetime import datetime
from pathlib import Path

LOG = Path("activity.log")

def log_event(user, action):
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with LOG.open("a", encoding="utf-8") as f:     # never truncates
        f.write(f"{stamp} | {user:6} | {action}\n")

log_event("asha", "uploaded practical file")
log_event("ravi", "downloaded admit card")
log_event("asha", "submitted feedback")

with LOG.open(encoding="utf-8") as f:
    entries = [line.rstrip("\n").split(" | ") for line in f]
print(len(entries), "entries")
print("by asha:", [e[2] for e in entries if e[1].strip() == "asha"])
