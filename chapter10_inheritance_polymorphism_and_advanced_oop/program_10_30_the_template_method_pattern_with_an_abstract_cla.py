from abc import ABC, abstractmethod

class Report(ABC):
    def generate(self, rows):              # concrete: the fixed recipe
        lines = [self.header()]
        lines += [self.format_row(r) for r in rows]
        lines.append(self.footer(len(rows)))
        return "\n".join(lines)

    @abstractmethod
    def header(self): ...

    @abstractmethod
    def format_row(self, row): ...

    def footer(self, n):                   # concrete, overridable
        return f"({n} records)"

class AttendanceReport(Report):
    def header(self):
        return "Roll  Name    Attendance"
    def format_row(self, row):
        roll, name, pct = row
        flag = "" if pct >= 75 else "  << short"
        return f"{roll:<6}{name:<8}{pct:>5}%{flag}"

rows = [(21, "Asha", 92), (22, "Ravi", 68), (23, "Meera", 81)]
print(AttendanceReport().generate(rows))
