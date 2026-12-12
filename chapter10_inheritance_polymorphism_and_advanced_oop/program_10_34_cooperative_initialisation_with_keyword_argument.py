from datetime import datetime

class Named:
    def __init__(self, *, name, **kwargs):
        super().__init__(**kwargs)          # pass the rest along
        self.name = name

class Timestamped:
    def __init__(self, *, created=None, **kwargs):
        super().__init__(**kwargs)
        self.created = created or datetime(2026, 11, 14, 10, 0)

class Tagged:
    def __init__(self, *, tags=(), **kwargs):
        super().__init__(**kwargs)
        self.tags = list(tags)

class Record(Named, Timestamped, Tagged):
    def __init__(self, *, record_id, **kwargs):
        super().__init__(**kwargs)
        self.record_id = record_id

r = Record(record_id=7, name="Admission form", tags=["2026", "B.Tech"])
print(r.record_id, r.name, r.created, r.tags)
print([c.__name__ for c in Record.__mro__])
try:
    Record(record_id=8, name="x", colour="red")   # a misspelt keyword
except TypeError as e:
    print("TypeError:", e)
