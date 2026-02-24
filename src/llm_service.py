import google.generativeai as genai
from src.config import Config
from src.prompts import SYSTEM_INSTRUCTION

class GeminiService:
    def __init__(self):
        try:
            genai.configure(api_key=Config.API_KEY)
            self.model = genai.GenerativeModel(
                model_name=Config.MODEL_NAME,
                system_instruction=SYSTEM_INSTRUCTION
            )
        except Exception as e:
            print(f"Error initializing Gemini: {e}")
            raise e

    def start_chat(self, history=None):
        """Initializes a chat session with history if provided."""
        if history is None:
            history = []
        return self.model.start_chat(history=history)

    def get_response(self, chat_session, user_input):
        """Sends message to API and returns text response."""
        try:
            response = chat_session.send_message(user_input)
            return response.text
        except Exception as e:
            # Fallback mechanism / Error logging
            print(f"API Error: {e}")
            return "I'm having trouble connecting to the career database right now. Please try again in a moment."