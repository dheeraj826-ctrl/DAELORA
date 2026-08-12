from tts import speak
from commands import handle_command


if __name__ == "__main__":
    print("""
    ================================
           DELORA v0.1
    ================================
    """)

    while True:
        user_input = input("\nDAELORA > ").strip()

        response, should_quit = handle_command(user_input)

        if response is not None:
            print(f"DAELORA > {response}")
            speak(response)

        elif user_input:
            speak(user_input)

        if should_quit:
            break