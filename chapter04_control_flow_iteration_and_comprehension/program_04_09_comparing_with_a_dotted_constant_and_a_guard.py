class Limits:
    MAX_SEATS = 60

for requested in (60, 45):
    match requested:
        case Limits.MAX_SEATS:       # a dotted name is compared
            print(requested, "-> the hall is exactly full")
        case n if n < Limits.MAX_SEATS:
            print(requested, "-> seats free:", Limits.MAX_SEATS - n)
