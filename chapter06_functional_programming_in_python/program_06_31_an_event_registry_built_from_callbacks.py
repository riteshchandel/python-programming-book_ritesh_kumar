handlers = {}                          # event name -> callbacks

def on(event, callback):
    handlers.setdefault(event, []).append(callback)

def emit(event, **data):
    for callback in handlers.get(event, []):
        callback(**data)

on("order_placed", lambda order_id, amount, **_:
   print(f"Email: order {order_id} confirmed (Rs. {amount})"))
on("order_placed", lambda order_id, **_:
   print(f"Warehouse: pack order {order_id}"))
on("order_placed", lambda amount, **_:
   print("Fraud check: review" if amount > 50000 else
         "Fraud check: ok"))

emit("order_placed", order_id="A1023", amount=2499)
emit("order_placed", order_id="A1024", amount=75000)
emit("order_cancelled", order_id="A1023")     # no handlers: nothing
