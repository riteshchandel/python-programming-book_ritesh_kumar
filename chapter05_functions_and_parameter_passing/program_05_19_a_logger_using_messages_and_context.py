def log_message(level, *messages, **context):
    text = " ".join(str(m) for m in messages)
    details = ", ".join(f"{k}={v}" for k, v in context.items())
    if details:
        print(f"[{level}] {text} ({details})")
    else:
        print(f"[{level}] {text}")

log_message("INFO", "Model", "trained", accuracy=0.94, epochs=20)
log_message("WARN", "Disk usage at", 91, "%")
log_message("ERROR", "Login failed", user="ravi", attempts=3)
