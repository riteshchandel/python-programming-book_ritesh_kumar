def pipe(value, *functions):
    for function in functions:
        value = function(value)
    return value

def strip_spaces(text):
    return text.strip()

def lower(text):
    return text.lower()

def drop_plus_tag(email):        # "ravi+bank@x.com" -> "ravi@x.com"
    user, _, domain = email.partition("@")
    return user.split("+")[0] + "@" + domain

raw = ["  Asha.K@Gmail.com ", "ravi+bank@Yahoo.co.in",
       "RAVI@yahoo.co.in", " neha@adgips.ac.in"]

clean = [pipe(e, strip_spaces, lower, drop_plus_tag) for e in raw]
for before, after in zip(raw, clean):
    print(f"{before!r:26} -> {after}")
print("Unique accounts:", len(set(clean)))
