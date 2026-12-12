# Fixed-width records: roll (3) + space + status (6) + newline
with open("seats.txt", "w", encoding="ascii") as f:
    f.write("101 BOOKED\n102 FREE  \n103 FREE  \n")

RECORD = 11                                # bytes per record
with open("seats.txt", "r+", encoding="ascii") as f:
    f.seek(1 * RECORD + 4)                 # status field of record 2
    f.write("BOOKED")                      # overwrite in place
with open("seats.txt", encoding="ascii") as f:
    print(f.read(), end="")

with open("seats.txt", "r+", encoding="ascii") as f:
    f.truncate(2 * RECORD)                 # keep the first two records
with open("seats.txt", encoding="ascii") as f:
    print(repr(f.read()))
