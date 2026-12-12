bill = 2400
friends = input("How many friends share the bill? ")
try:
    share = bill / int(friends)
    print(f"Each pays Rs. {share:.2f}")
except ValueError:
    print("Please enter a whole number.")
except ZeroDivisionError:
    print("At least one person must pay.")
print("Program continues normally")
