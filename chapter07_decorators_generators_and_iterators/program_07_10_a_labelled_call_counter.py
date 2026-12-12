from functools import wraps

def count_calls(label):
    def decorator(function):
        calls = 0
        @wraps(function)
        def wrapper(*args, **kwargs):
            nonlocal calls
            calls += 1
            print(f"[{label}] call {calls}")
            return function(*args, **kwargs)
        wrapper.call_count = lambda: calls
        return wrapper
    return decorator

@count_calls("Report")
def generate_report(name):
    return f"Report created for {name}"

@count_calls("OTP")
def send_otp(mobile):
    return f"OTP sent to {mobile}"

print(generate_report("Anita"))
print(generate_report("Rahul"))
print(send_otp("98xxxxxx01"))
print(generate_report.call_count(), send_otp.call_count())
