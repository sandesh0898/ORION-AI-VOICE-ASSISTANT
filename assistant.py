from voice_input import listen_to_user
from ai_engine import ask_gemini
from voice_output import speak


def start_assistant():
    print("\n================================")
    print("       ORION AI ASSISTANT")
    print("================================")

    speak("Hello! I am Orion. How can I help you today?")

    while True:
        print("\nORION: I am listening...")

        user_text = listen_to_user()

        if not user_text:
            continue

        # Exit command
        if user_text.lower().strip() in ["exit", "quit", "stop", "goodbye"]:
            speak("Goodbye! Have a great day.")
            print("ORION: Assistant stopped.")
            break

        print("\nORION: Thinking...")

        # Get response from Gemini
        response = ask_gemini(user_text)

        print("\nORION:", response)

        # Speak Gemini's response
        speak(response)


if __name__ == "__main__":
    start_assistant()