import math
import statistics
import random
import json
from datetime import date
from pathlib import PurePosixPath

marks = [72, 85, 64, 91, 78]
print("sqrt(144)  :", math.sqrt(144))
print("mean, stdev:", statistics.mean(marks),
      round(statistics.stdev(marks), 2))

random.seed(2026)                     # reproducible "random" values
print("dice rolls :", [random.randint(1, 6) for _ in range(5)])

exam, today = date(2026, 12, 7), date(2026, 11, 13)
print("days to end-term exam:", (exam - today).days)

record = json.dumps({"name": "Asha", "sgpa": 7.86})
print("JSON text  :", record)
print("file suffix:", PurePosixPath("reports/result.pdf").suffix)
