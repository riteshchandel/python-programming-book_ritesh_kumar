def countdown(number):
    if number <= 0:                     # base case
        print("Start!")
        return
    print(number)
    countdown(number - 1)              # recursive case

countdown(3)
