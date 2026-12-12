from itertools import product

formats = ["Plain", "HTML", "PDF"]
channels = ["Email", "SMS", "WhatsApp", "Push"]

# Inheritance only: one subclass for every combination
subclasses = [f + c + "Notifier"
              for f, c in product(formats, channels)]
print(len(subclasses), "subclasses, e.g.", subclasses[:2])

# Composition: one class per format and per channel, combined freely
print(len(formats) + len(channels), "component classes")
