from functools import partial

def price_with_tax(price, rate):
    return round(price * (1 + rate / 100), 2)

gst_5 = partial(price_with_tax, rate=5)      # food items
gst_18 = partial(price_with_tax, rate=18)    # electronics
print(gst_5(200), gst_18(200))

from_binary = partial(int, base=2)           # fix a keyword
print(from_binary("101101"), from_binary("11111111"))

square = partial(pow, exp=2)
print(list(map(square, [1, 2, 3, 4])))
print(gst_18.func.__name__, gst_18.keywords)
