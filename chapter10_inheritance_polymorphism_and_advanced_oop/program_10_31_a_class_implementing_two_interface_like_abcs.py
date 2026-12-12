from abc import ABC, abstractmethod

class Readable(ABC):
    @abstractmethod
    def read(self): ...

class Writable(ABC):
    @abstractmethod
    def write(self, text): ...

class MemoryFile(Readable, Writable):      # implements two interfaces
    def __init__(self):
        self._parts = []
    def write(self, text):
        self._parts.append(text)
    def read(self):
        return "".join(self._parts)

class Keyboard(Readable):                  # only one of them
    def read(self):
        return "typed text"

def copy_into(src: Readable, dst: Writable):
    dst.write(src.read())

f = MemoryFile()
copy_into(Keyboard(), f)
f.write(" + more")
print(f.read())
print(isinstance(f, Readable), isinstance(f, Writable),
      isinstance(Keyboard(), Writable))
