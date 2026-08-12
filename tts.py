import subprocess

def speak(text):
    subprocess.run([
        "espeak",
        "-v", "en-us",
        "-s", "140",
        "-p", "45",
        text
    ])