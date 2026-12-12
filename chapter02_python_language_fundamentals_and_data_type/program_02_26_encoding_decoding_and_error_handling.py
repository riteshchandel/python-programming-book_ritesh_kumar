text = "नमस्ते Python"
encoded = text.encode("utf-8")
print(type(text).__name__, type(encoded).__name__)
print(encoded[:12], "...")
decoded = encoded.decode("utf-8")
print(decoded, text == decoded)

try:
    print("café".encode("ascii"))
except UnicodeEncodeError as error:
    print("Encoding failed:", error.reason)
    print("  cannot encode", repr(error.object[error.start]),
          "at position", error.start)

data = b"caf\xff"
print(data.decode("utf-8", errors="replace"))
