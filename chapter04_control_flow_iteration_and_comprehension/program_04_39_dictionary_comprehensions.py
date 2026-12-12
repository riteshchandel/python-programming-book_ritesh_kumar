square_map = {number: number ** 2 for number in range(1, 6)}
print(square_map)

codes = {"Delhi": "DL", "Haryana": "HR", "Punjab": "PB"}
print({code: state for state, code in codes.items()})

marks = {"Asha": 82, "Ravi": 46, "Meera": 91, "Kabir": 68}
print({name: score for name, score in marks.items() if score >= 60})

pairs = [("A", 10), ("B", 20), ("A", 30)]
print({key: value for key, value in pairs})   # the later 'A' wins
