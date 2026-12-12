class PlainFormatter:
    def render(self, title, body):
        return f"{title}: {body}"

class HTMLFormatter:
    def render(self, title, body):
        return f"<h1>{title}</h1><p>{body}</p>"

class EmailSender:
    def send(self, to, text):
        return f"EMAIL {to} <- {text}"

class SMSSender:
    def send(self, to, text):
        return f"SMS {to} <- {text[:30]}"

class Notifier:
    def __init__(self, formatter, sender):     # injected components
        self.formatter = formatter
        self.sender = sender

    def notify(self, to, title, body):
        text = self.formatter.render(title, body)
        return self.sender.send(to, text)

n1 = Notifier(HTMLFormatter(), EmailSender())
n2 = Notifier(PlainFormatter(), SMSSender())
print(n1.notify("asha@example.com", "Result", "SGPA 9.1"))
print(n2.notify("+91-98xxxxxx10", "Result", "SGPA 9.1"))
n2.sender = EmailSender()                      # swapped at run time
print(n2.notify("ravi@example.com", "Fee due", "Rs. 52,000 by 30 Nov"))
