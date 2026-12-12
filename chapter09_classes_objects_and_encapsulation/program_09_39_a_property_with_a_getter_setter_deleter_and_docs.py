class Profile:
    def __init__(self, user):
        self.user = user
        self._email = None

    def _get_email(self):
        return self._email

    def _set_email(self, value):
        value = value.strip().lower()
        if value.count("@") != 1 or "." not in value.split("@")[1]:
            raise ValueError(f"invalid email: {value}")
        self._email = value

    def _del_email(self):
        self._email = None

    email = property(_get_email, _set_email, _del_email,
                     "The user's contact email.")

p = Profile("asha")
p.email = "  Asha.K@Example.COM "
print(p.email)
del p.email
print(p.email)
try:
    p.email = "asha.example.com"
except ValueError as e:
    print("ValueError:", e)
print(Profile.email.__doc__)
