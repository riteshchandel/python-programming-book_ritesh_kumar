log = """2026-11-13 09:00:01 INFO  payments  order A1 paid
2026-11-13 09:00:04 ERROR payments  gateway timeout
2026-11-13 09:01:10 WARN  search    slow query 2.4s
2026-11-13 09:02:45 ERROR auth      invalid token
2026-11-13 09:03:02 ERROR payments  gateway timeout
2026-11-13 09:04:30 INFO  auth      user ravi logged in"""

# Pure functions: parsing and selection
def parse(line):
    date, time, level, service, *message = line.split()
    return {"time": time, "level": level, "service": service,
            "message": " ".join(message)}

def is_error(record):
    return record["level"] == "ERROR"

records = [parse(line) for line in log.splitlines()]
errors = [r for r in records if is_error(r)]
by_service = {}
for r in errors:                       # imperative grouping
    by_service.setdefault(r["service"], []).append(r["time"])

# Imperative shell: reporting
print(f"{len(errors)} errors in {len(records)} lines")
for service, times in sorted(by_service.items()):
    print(f"  {service:9} {len(times)}  at {', '.join(times)}")
