"""Gregorian leap-year rule: divisible by 4, except century years
that are not divisible by 400."""

for year in (2024, 2026, 1900, 2000, 2100):
    # nested version
    if year % 4 == 0:
        if year % 100 == 0:
            leap = year % 400 == 0
        else:
            leap = True
    else:
        leap = False

    # one condition with and / or
    same = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
    print(year, "leap" if leap else "not leap", leap == same)
