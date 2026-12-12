from collections.abc import MutableMapping

class HeaderDict(MutableMapping):
    """HTTP headers: keys compare without regard to case."""
    def __init__(self, *args, **kwargs):
        self._data = {}             # lower-case key -> (key, value)
        self.update(*args, **kwargs)

    def __getitem__(self, key):
        return self._data[key.lower()][1]

    def __setitem__(self, key, value):
        self._data[key.lower()] = (key, value)

    def __delitem__(self, key):
        del self._data[key.lower()]

    def __iter__(self):
        return (original for original, _ in self._data.values())

    def __len__(self):
        return len(self._data)

headers = HeaderDict({"Content-Type": "text/html"}, Server="nginx")
headers["content-length"] = "1024"
print(headers["CONTENT-TYPE"], headers.get("server"), len(headers))
print("Content-Length" in headers, list(headers))
headers.pop("SERVER")                     # provided by MutableMapping
print(dict(headers.items()))
