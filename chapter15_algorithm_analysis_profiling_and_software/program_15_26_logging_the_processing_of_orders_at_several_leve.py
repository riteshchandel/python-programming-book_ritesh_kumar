import logging, sys

logging.basicConfig(stream=sys.stdout, level=logging.INFO,
                    format="%(levelname)-8s %(name)s: %(message)s")
log = logging.getLogger("orders")

def process(order):
    log.debug("processing %r", order)          # hidden at INFO level
    item, qty = order["item"], int(order["qty"])
    if qty > 50:
        log.warning("unusually large order: %d x %s", qty, item)
    return qty

orders = [{"item": "tea", "qty": "2"}, {"item": "samosa", "qty": "80"},
          {"item": "lassi"}, {"item": "thali", "qty": "two"}]
done = items = 0
for number, order in enumerate(orders, start=1):
    try:
        items += process(order)
        done += 1
    except KeyError as e:
        log.error("order %d skipped: missing field %s", number, e)
    except ValueError:
        log.exception("order %d skipped: bad quantity", number)
log.info("%d of %d orders processed, %d items", done, len(orders),
         items)
