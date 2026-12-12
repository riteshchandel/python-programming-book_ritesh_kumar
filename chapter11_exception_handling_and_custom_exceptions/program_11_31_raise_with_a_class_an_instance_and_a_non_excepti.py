for attempt in range(3):
    try:
        if attempt == 0:
            raise ValueError            # a class: Python creates it
        elif attempt == 1:
            raise ValueError("bad input")   # an instance
        else:
            raise "something went wrong"     # not an exception object
    except Exception as e:
        print(f"{type(e).__name__}: {e!r}")
