coding_club = {"Asha", "Ravi", "Meera", "Kabir"}
robotics_club = {"Meera", "Dev", "Kabir", "Sara"}
nss = {"Ravi", "Sara", "Nisha"}

print("both clubs        :", sorted(coding_club & robotics_club))
print("any club          :", len(coding_club | robotics_club | nss))
print("coding only       :", sorted(coding_club - robotics_club - nss))
print("exactly one of two:", sorted(coding_club ^ robotics_club))
print("disjoint?         :", coding_club.isdisjoint({"Omar"}),
      "| subset?", {"Asha", "Ravi"} <= coding_club)
active = set()
for club in (coding_club, robotics_club, nss):
    active |= club                      # in-place union
print("students in at least one activity:", len(active))
frozen = frozenset(coding_club)         # hashable, usable as a key
print({frozen: "2026 team"}[frozenset(coding_club)])
