def error_records(lines):
    for line in lines:
        line = line.strip()
        if line and " ERROR " in line:
            date, time, level, service, *message = line.split()
            yield time, service, " ".join(message)

with open("server.log", encoding="utf-8") as file:   # lazy file read
    for time, service, message in error_records(file):
        print(f"{time}  {service:9} {message}")

with open("server.log", encoding="utf-8") as file:
    print("ERROR lines:", sum(1 for _ in error_records(file)))
