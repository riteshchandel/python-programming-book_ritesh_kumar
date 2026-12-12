ROUTES = {}                          # URL path -> handler function

def route(path):
    def register(function):
        ROUTES[path] = function       # side effect at decoration time
        return function               # function itself unchanged
    return register

@route("/")
def home():
    return "Welcome to the student portal"

@route("/results")
def results():
    return "Semester results will appear here"

def handle(path):
    handler = ROUTES.get(path)
    return handler() if handler else "404 Not Found"

print(sorted(ROUTES))                # filled before any request
for path in ("/", "/results", "/fees"):
    print(f"GET {path:9} -> {handle(path)}")
