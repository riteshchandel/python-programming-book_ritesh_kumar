from collections import Counter

# Live example: can the canteen cook 40 plates of veg pulao?
per_plate = Counter(rice_g=80, peas_g=20, carrot_g=15, oil_ml=10)
needed = Counter({item: q * 40 for item, q in per_plate.items()})
in_stock = Counter(rice_g=3500, peas_g=700, carrot_g=600, oil_ml=350)

shortage = needed - in_stock
for item in per_plate:
    print(f"{item:9} needed {needed[item]:5} stock {in_stock[item]:5}")
print("shortage:", dict(shortage) or "none")
plates = min(in_stock[i] // q for i, q in per_plate.items())
print("plates possible with current stock:", plates)
