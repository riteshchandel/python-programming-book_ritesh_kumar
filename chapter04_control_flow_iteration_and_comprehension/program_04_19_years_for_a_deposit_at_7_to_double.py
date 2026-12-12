"""How many years does a fixed deposit take to double?"""
import math

principal = 100_000.0
rate = 0.07                     # 7% per year, compounded yearly
balance = principal
years = 0

while balance < 2 * principal:
    balance *= 1 + rate
    years += 1
    print(f"Year {years:2}: Rs. {balance:,.2f}")

print("Years by loop    :", years)
print("Years by formula :", math.ceil(math.log(2) / math.log(1+rate)))
