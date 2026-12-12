import pickle

class Harmless:
    """Unpickling this object calls a function of the sender's choice.
    Here it only prints; a malicious file could do anything."""
    def __reduce__(self):
        return (print, ("code chosen by the file's author has run!",))

payload = pickle.dumps(Harmless())
print("the payload is", len(payload), "bytes of 'data'")
pickle.loads(payload)                    # merely LOADING runs it
