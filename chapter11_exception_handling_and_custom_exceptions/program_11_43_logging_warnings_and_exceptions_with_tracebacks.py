import logging, sys

logging.basicConfig(stream=sys.stdout, level=logging.INFO,
                    format="%(levelname)-8s %(name)s: %(message)s")
log = logging.getLogger("fees")

def collect(student, amount_text):
    try:
        amount = int(amount_text)
    except ValueError:
        log.warning("rejected amount %r for %s", amount_text, student)
        return
    try:
        rate = 1000 // (amount - amount)      # a hidden bug
    except ZeroDivisionError:
        log.exception("unexpected failure for %s", student)
        return
    log.info("collected %d from %s", amount, student)

collect("Asha", "52000")
collect("Ravi", "fifty")
