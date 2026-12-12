# Seating plan for a 3 x 3 exam hall: 0 = empty, 1 = occupied
wrong_hall = [[0] * 3] * 3          # three references to ONE row
wrong_hall[0][0] = 1
print(wrong_hall)

right_hall = [[0] * 3 for _ in range(3)]   # three separate rows
right_hall[0][0] = 1
print(right_hall)
print(wrong_hall[0] is wrong_hall[1], right_hall[0] is right_hall[1])
