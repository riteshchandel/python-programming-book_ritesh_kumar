import csv

with open("students.csv", encoding="utf-8", newline="") as f:
    reader = csv.reader(f)
    header = next(reader)                    # the first row
    rows = [row for row in reader]
print(header, len(rows), "rows")
print(rows[0], "| marks type:", type(rows[0][3]).__name__)

products = [["P01", "Notebook A4", 120, 45.5],
            ["P02", "Gel Pen, blue", 300, 12.0],
            ["P03", 'Stapler "Heavy"', 35, 149.0]]
with open("products.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["sku", "name", "qty", "price"])
    w.writerows(products)
with open("products.csv", encoding="utf-8", newline="") as f:
    print(f.read(), end="")
