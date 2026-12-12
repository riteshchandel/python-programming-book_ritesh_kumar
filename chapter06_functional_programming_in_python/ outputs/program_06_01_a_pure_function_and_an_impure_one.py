def final_price(price, rate):          # pure
    return price * (1 - rate)

usd_rate = 83.2                          # external state
calls = 0

def to_rupees(dollars):                  # impure: reads and writes
    global calls                         # state outside its arguments
    calls += 1
    return round(dollars * usd_rate, 2)

print(final_price(1000, 0.10), final_price(1000, 0.10))
print(to_rupees(50))
usd_rate = 84.1                          # someone changes the rate
print(to_rupees(50))                     # same input, new answer
print("to_rupees was called", calls, "times")
