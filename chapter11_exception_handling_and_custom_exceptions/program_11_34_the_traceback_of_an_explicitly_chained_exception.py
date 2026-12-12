def read_port(text):
    try:
        return int(text)
    except ValueError as e:
        raise RuntimeError("port setting must be a number") from e

read_port("80a")
