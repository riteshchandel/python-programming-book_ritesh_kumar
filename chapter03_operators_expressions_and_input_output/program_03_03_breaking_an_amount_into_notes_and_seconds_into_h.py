"""Split a cash withdrawal into notes, as an ATM does."""
amount = 2_800
notes = [500, 200, 100]

remaining = amount
for note in notes:
    count = remaining // note        # how many notes of this value
    remaining = remaining % note     # what is still left to pay
    print(f"Rs. {note:>3} x {count}")

print("Left over:", remaining)

seconds = 9_365                     # duration of a long video
hours, rest = divmod(seconds, 3600)
minutes, secs = divmod(rest, 60)
print(f"{seconds} s = {hours} h {minutes} min {secs} s")
