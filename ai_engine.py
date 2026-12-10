import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Get Gemini API key
API_KEY = os.getenv("GEMINI_API_KEY")

# Initialize Gemini client
client = genai.Client(api_key=API_KEY) if API_KEY else None


def ask_gemini(user_question):

    """
    Send a question to Gemini AI and return its response.
    """

    if not client:
        return "Gemini API key is missing. Please configure your .env file."

    if not user_question.strip():
        return "Please enter a question."

    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=user_question
        )

        if response.text:
            return response.text

        return "Sorry, I could not generate a response."

    except Exception as error:
        print(f"Gemini API Error: {error}")
        return "Sorry, I am having trouble connecting to the AI service."


# Test the AI engine
if __name__ == "__main__":

    question = input("Ask ORION something: ")

    answer = ask_gemini(question)

    print("\nORION:", answer)