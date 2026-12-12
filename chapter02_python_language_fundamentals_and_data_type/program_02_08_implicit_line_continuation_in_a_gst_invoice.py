"""GST invoice total written with implicit line continuation."""
taxable_value = 18_500.00      # value of goods in rupees
cgst_rate = 0.09               # central GST, 9%
sgst_rate = 0.09               # state GST, 9%

invoice_total = (
    taxable_value
    + taxable_value * cgst_rate
    + taxable_value * sgst_rate
)

items = [
    "Laptop bag",
    "Wireless mouse",
    "USB-C hub",
]

print("Items        :", ", ".join(items))
print("Invoice total:", invoice_total)
