MAX_TRIES = 3
for attempt in range(1, MAX_TRIES + 1):
    text = input(f"Attempt {attempt}: enter your roll number: ")
    try:
        roll = int(text)
        break                             # success: leave the loop
    except ValueError:
        print("  roll numbers contain digits only")
else:
    roll = None                           # the loop never broke
    print("Too many invalid attempts; please contact the office.")
print("roll =", roll)
