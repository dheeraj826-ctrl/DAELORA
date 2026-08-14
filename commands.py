from datetime import datetime

now = datetime.now()

def help_command():
    return """
    Available commands:

      date  - tells current date
      time  - tells current time
      help  - show commands
      q     - quit

    Type anything else and DAELORA will speak it.
    """


def date_command():
    present_date = now.strftime("%A, %d %B %Y")
    return f"It's {present_date}"

def time_command():
    present_time = now.strftime("%I : %M : %S %p")
    return f"Now it's {present_time}"

def quit_command():
    return "Goodbye"


COMMANDS = {
    "date": date_command,
    "time": time_command,
    "help": help_command,
    "q": quit_command,
}

def handle_command(user_input):
    command = user_input.lower()

    if command in COMMANDS:
        response = COMMANDS[command]()
        should_quit = command == "q"
        return response, should_quit

    return None, False