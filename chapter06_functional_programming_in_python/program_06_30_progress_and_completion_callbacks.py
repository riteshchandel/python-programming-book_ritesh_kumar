def download(filename, size_kb, on_progress, on_complete):
    done = 0
    while done < size_kb:
        done = min(done + 400, size_kb)
        on_progress(filename, done * 100 // size_kb)
    on_complete(filename)

def show_bar(name, percent):
    print(f"  {name}: [{'#' * (percent // 10):<10}] {percent}%")

def notify(name):
    print(f"  Done: {name} saved to Downloads")

download("report.pdf", 1000, show_bar, notify)
download("notes.txt", 300, lambda n, p: None,      # silent progress
         lambda n: print(f"  {n} ready"))
