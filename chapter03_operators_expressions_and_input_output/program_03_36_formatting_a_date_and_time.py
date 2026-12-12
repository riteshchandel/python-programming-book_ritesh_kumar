from datetime import datetime

exam = datetime(2026, 11, 9, 14, 30)
print(exam.strftime("%d-%m-%Y"))
print(exam.strftime("%Y-%m-%d %H:%M"))
print(exam.strftime("%A, %d %B %Y, %I:%M %p"))
print(f"{exam:%d/%m/%Y}")          # the same codes inside an f-string
