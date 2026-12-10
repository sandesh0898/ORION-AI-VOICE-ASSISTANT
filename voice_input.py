import speech_recognition as sr


def listen_to_user():

    """
    Listen to the user's voice and convert it into text.
    """

    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:

            print("\nORION: Listening... Speak now!")

            # Adjust microphone for background noise
            recognizer.adjust_for_ambient_noise(source, duration=0.8)

            # Capture voice input
            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=15
            )

            print("ORION: Processing your voice...")

            # Convert speech into text
            text = recognizer.recognize_google(audio)

            print("You:", text)

            return text

    except sr.WaitTimeoutError:
        print("ORION: I didn't hear anything. Try again.")
        return None

    except sr.UnknownValueError:
        print("ORION: Sorry, I couldn't understand your voice.")
        return None

    except sr.RequestError:
        print("ORION: Speech recognition service is unavailable.")
        return None

    except OSError as error:
        print("ORION: Microphone problem:", error)
        return None


# Test voice recognition
if __name__ == "__main__":

    print("===== ORION VOICE RECOGNITION =====")

    user_text = listen_to_user()

    if user_text:
        print("\nRecognized Text:", user_text)