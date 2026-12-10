import pyttsx3


# Initialize text-to-speech engine
engine = pyttsx3.init()

# Configure voice settings
engine.setProperty("rate", 170)
engine.setProperty("volume", 1.0)


def speak(text):

    """
    Convert text into speech and speak it aloud.
    """

    if not text:
        return

    try:
        engine.say(text)
        engine.runAndWait()

    except Exception as error:
        print("ORION Voice Error:", error)


# Test voice output
if __name__ == "__main__":

    print("===== ORION VOICE OUTPUT =====")

    speak("Hello! I am Orion, your personal AI voice assistant.")

    print("ORION finished speaking.")