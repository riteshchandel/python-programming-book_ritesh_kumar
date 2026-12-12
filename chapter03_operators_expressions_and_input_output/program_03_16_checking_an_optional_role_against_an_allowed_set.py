role = "editor"
allowed_roles = {"admin", "editor", "reviewer"}

if (role is not None) and (role in allowed_roles):
    print("Access category accepted")
else:
    print("Access category rejected")
