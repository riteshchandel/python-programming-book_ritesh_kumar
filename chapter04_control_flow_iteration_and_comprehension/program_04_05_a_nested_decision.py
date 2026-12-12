age = 20
has_licence = True

if age >= 18:
    if has_licence:
        print("The person may drive.")
    else:
        print("A valid driving licence is required.")
else:
    print("The person is below the permitted age.")
