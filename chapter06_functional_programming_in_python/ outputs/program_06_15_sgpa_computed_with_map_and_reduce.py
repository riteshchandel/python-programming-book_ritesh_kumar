from functools import reduce

# Grade points on a 10-point scale
POINTS = {"O": 10, "A+": 9, "A": 8, "B+": 7, "B": 6,
          "C": 5, "P": 4, "F": 0}

courses = [("Python Programming", 4, "A+"),
           ("Python Lab", 1, "O"),
           ("Applied Mathematics", 4, "B+"),
           ("Digital Logic", 3, "A"),
           ("Communication Skills", 2, "B")]

credits = list(map(lambda c: c[1], courses))
points = list(map(lambda c: POINTS[c[2]], courses))
earned = map(lambda cr, gp: cr * gp, credits, points)
sgpa = reduce(lambda a, x: a + x, earned, 0) / sum(credits)

print("Credits      :", credits)
print("Grade points :", points)
print(f"SGPA         : {sgpa:.2f}")
