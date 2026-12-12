first = "Data"
second = "Science"
combined = first + " " + second
print(combined)
print("-" * 12)
print("Science" in combined)

raw_name = "  Asha Sharma  "
print("[" + raw_name.strip() + "]")

subjects = "Python,Data Science,Algorithms"
subject_list = subjects.split(",")
print(subject_list)
print(" | ".join(subject_list))
print("Straße".lower() == "STRASSE".lower())
print("Straße".casefold() == "STRASSE".casefold())
