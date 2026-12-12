words = ["data", "science", "data", "python", "science"]
print(sorted({len(word) for word in words}))

emails = ["Asha@ADGIPS.ac.in", " asha@adgips.ac.in", "ravi@gmail.com",
          "RAVI@gmail.com ", "meera@yahoo.com"]
unique = {email.strip().lower() for email in emails}
print(len(emails), "entries,", len(unique), "unique addresses")
print(sorted(unique))
