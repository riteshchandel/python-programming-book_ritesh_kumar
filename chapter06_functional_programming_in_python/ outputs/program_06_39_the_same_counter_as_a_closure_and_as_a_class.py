def make_counter():
    count = 0
    def increment():
        nonlocal count
        count += 1
        return count
    return increment

class Counter:
    def __init__(self):
        self.count = 0
    def increment(self):
        self.count += 1
        return self.count

c1, c2 = make_counter(), Counter()
for _ in range(3):
    a, b = c1(), c2.increment()
print("closure:", a, " class:", b)
print("class state is visible:", c2.count)
c2.count = 100                       # and can be changed from outside
print("after outside change  :", c2.increment())
