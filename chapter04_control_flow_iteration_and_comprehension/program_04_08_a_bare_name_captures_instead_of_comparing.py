MAX_SEATS = 60
requested = 45

match requested:
    case MAX_SEATS:       # a bare name CAPTURES; it does not compare
        print("Matched; MAX_SEATS is now", MAX_SEATS)
