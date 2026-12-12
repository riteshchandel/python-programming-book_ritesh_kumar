class Printer:
    def __init__(self):
        self.pages_printed = 0

    def print_doc(self, pages):
        self.pages_printed += pages
        return f"printed {pages} pages"

class Scanner:
    def scan(self, doc):
        return f"scanned '{doc}' at 600 dpi"

class AllInOne(Printer, Scanner):        # two direct bases
    def copy(self, doc, pages):
        return self.scan(doc) + "; " + self.print_doc(pages)

mfd = AllInOne()
print(mfd.copy("Aadhaar card", 2))
print(mfd.print_doc(10), "| total", mfd.pages_printed)
print(AllInOne.__bases__)
print(isinstance(mfd, Printer), isinstance(mfd, Scanner))
