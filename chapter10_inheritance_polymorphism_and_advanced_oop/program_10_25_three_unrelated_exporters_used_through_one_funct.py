import json

class CSVExporter:
    def export(self, rows):
        return "\n".join(",".join(map(str, r)) for r in rows)

class JSONExporter:
    def export(self, rows):
        return json.dumps(rows)

class MarkdownExporter:
    def export(self, rows):
        return "\n".join("| " + " | ".join(map(str, r)) + " |"
                         for r in rows)

def publish(exporter, rows):
    """Works with ANY object that has an export(rows) method."""
    return exporter.export(rows)

marks = [["Asha", 88], ["Ravi", 74]]
for e in (CSVExporter(), JSONExporter(), MarkdownExporter()):
    print(type(e).__name__)
    print(publish(e, marks))
print([c.__bases__ for c in (CSVExporter, JSONExporter)])  # no family
