import subprocess
from datetime import datetime


def speak(text):
    subprocess.run([
        "espeak-ng",
        "-v", "en-us",
        "-s", "140",
        "-p", "45",
        text
    ])


def show_help():
    print("""
Available commands:
date  - tells current date
time  - tells current time
help  - show commands
q     - quit

Type anything else and DAELORA will speak it.
    """)


if __name__ == "__main__":
    print("""
    ================================
           DELORA v0.1
    ================================
    """)

    show_help()

    while True:
        user_input = input("DAELORA >").strip()

        if user_input.lower() == "q":
            speak("GoodBye")
            break

        elif user_input.lower() == "help":
            show_help()

        elif user_input.lower() == "date":
            current_date = datetime.now().strftime("%d %B %Y")  # %B - month name, %m - month number
            print(f"DAELORA: Today's date is {current_date}")
            speak(f"Today's date is {current_date}")

        elif user_input.lower() == "time":
            current_time = datetime.now().strftime("%H:%M:%S")
            print(f"DAELORA: now it's {current_time}")
            speak(f"now it's {current_time}")

        else:
            speak(user_input)