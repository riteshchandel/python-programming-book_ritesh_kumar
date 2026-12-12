def welcome_user(name):            # name is a parameter
    print("Welcome,", name)

def percentage(obtained, maximum):
    if maximum <= 0:
        return None
    return obtained / maximum * 100

def min_max(values):
    return min(values), max(values)

def show_status():
    print("Processing completed")

welcome_user("Meera")              # "Meera" is an argument
print(percentage(425, 500))
smallest, largest = min_max([12, 5, 19, 8])
print(smallest, largest)
result = show_status()
print("show_status() returned:", result)
