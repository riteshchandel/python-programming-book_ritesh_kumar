class Notification:
    def __init__(self, to):
        self.to = to

    def send(self, text):
        return f"(generic) to {self.to}: {text}"

class EmailNotification(Notification):
    def send(self, text):                 # replaces the base version
        return f"EMAIL to {self.to}: {text}"

class SMSNotification(Notification):
    def send(self, text):
        return f"SMS to {self.to}: {text[:20]}"   # 20-char limit

class InAppNotification(Notification):        # no override
    pass

alerts = [EmailNotification("asha@example.com"),
          SMSNotification("+91-98xxxxxx10"),
          InAppNotification("user#204")]
for a in alerts:
    print(a.send("Your order OD101 has been shipped today."))
