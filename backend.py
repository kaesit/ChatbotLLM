from google import genai
from google.genai import types
from dotenv import load_dotenv
import os

load_dotenv()


class Chatbot:
    def __init__(self):
        self.api_key = os.getenv("GOOGLE_API_KEY")
        self.client = genai.Client(api_key=self.api_key)

    def get_response(self, user_input):
        response = self.client.models.generate_content(
            model="gemini-3-flash-preview",
            contents=user_input,
            config=types.GenerateContentConfig(
                thinking_config=types.ThinkingConfig(thinking_level="low")
            ),
        )
        return response.text 


if __name__ == "__main__":
    chatbot = Chatbot()
    response = chatbot.get_response("give a joke on birds")
    print(response)
