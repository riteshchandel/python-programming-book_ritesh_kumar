match = "start"          # 'match' used as an ordinary name
command = match

match command:            # 'match' used as a keyword
    case "start":
        print("Starting")
    case "stop":
        print("Stopping")
    case _:
        print("Unknown command")
