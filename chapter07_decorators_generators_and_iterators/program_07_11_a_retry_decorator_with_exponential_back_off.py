from functools import wraps

def retry(max_attempts, exceptions=(Exception,), base_delay=0.5,
          sleep=None):
    if max_attempts < 1:
        raise ValueError("max_attempts must be at least 1")
    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return function(*args, **kwargs)
                except exceptions as error:
                    if attempt == max_attempts:
                        raise
                    delay = base_delay * 2 ** (attempt - 1)
                    print(f"  attempt {attempt} failed ({error}); "
                          f"waiting {delay} s")
                    if sleep:
                        sleep(delay)
        return wrapper
    return decorator

# A simulated payment gateway that times out twice, then succeeds
responses = iter([TimeoutError("gateway timeout")] * 2 + ["PAID"])

@retry(max_attempts=4, exceptions=(TimeoutError,))
def charge(order_id, amount):
    outcome = next(responses)
    if isinstance(outcome, Exception):
        raise outcome
    return f"order {order_id}: Rs. {amount} {outcome}"

print(charge("A1023", 2499))

@retry(max_attempts=3, exceptions=(TimeoutError,))
def always_down():
    raise TimeoutError("service unavailable")
try:
    always_down()
except TimeoutError as e:
    print("Gave up:", e)
