class LibraryError(Exception):
    """Base class for all library errors."""

class MemberError(LibraryError): pass
class UnknownMemberError(MemberError): pass
class LoanLimitError(MemberError): pass

class BookError(LibraryError): pass
class BookUnavailableError(BookError): pass

MEMBERS = {"M01": 2, "M02": 5}           # member -> books on loan
AVAILABLE = {"B10": True, "B11": False}
LIMIT = 5

def issue(member, book):
    if member not in MEMBERS:
        raise UnknownMemberError(member)
    if MEMBERS[member] >= LIMIT:
        raise LoanLimitError(f"{member} already has {LIMIT} books")
    if not AVAILABLE.get(book, False):
        raise BookUnavailableError(book)
    MEMBERS[member] += 1
    AVAILABLE[book] = False
    return f"{book} issued to {member}"

for m, b in [("M01", "B10"), ("M09", "B10"), ("M02", "B10"),
             ("M01", "B11")]:
    try:
        print(issue(m, b))
    except MemberError as e:              # all member problems
        print(f"member problem: {type(e).__name__}({e})")
    except LibraryError as e:             # any other library error
        print(f"library problem: {type(e).__name__}({e})")
