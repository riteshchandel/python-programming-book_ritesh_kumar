timetable = {
    "Mon": {"09:00": "Python", "11:00": "Maths"},
    "Tue": {"09:00": "Physics", "14:00": "Python Lab"},
}
timetable.setdefault("Wed", {})["10:00"] = "Communication"
timetable["Mon"]["14:00"] = "Python Lab"

for day, slots in timetable.items():
    print(day, sorted(slots.items()))

by_subject = {}
for day, slots in timetable.items():
    for time, subject in slots.items():
        by_subject.setdefault(subject, []).append(f"{day} {time}")
print(by_subject["Python Lab"])
print(timetable.get("Thu", {}).get("09:00", "free"))
