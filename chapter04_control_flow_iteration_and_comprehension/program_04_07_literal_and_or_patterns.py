command = "save"
match command:
    case "open":
        print("Opening a file")
    case "save":
        print("Saving the current file")
    case "close":
        print("Closing the file")
    case _:
        print("Unknown command")

for status in (201, 404, 503, 302):
    match status:
        case 200 | 201:
            message = "Successful response"
        case 400 | 401 | 403 | 404:
            message = "Client-side error"
        case 500 | 502 | 503:
            message = "Server-side error"
        case _:
            message = "Other status"
    print(status, message)
