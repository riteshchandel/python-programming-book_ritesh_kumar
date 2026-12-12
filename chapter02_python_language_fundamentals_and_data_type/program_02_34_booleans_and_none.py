age = 20
has_id = True
is_adult = age >= 18
can_enter = is_adult and has_id
print(is_adult, can_enter, type(can_enter))

print(True + True, isinstance(True, int))

numbers = [4, 2, 9]
outcome = numbers.sort()
print(numbers, outcome, type(outcome))
