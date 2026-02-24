import os
from dotenv import load_dotenv


load_dotenv()

class Config:
    API_KEY = os.getenv("GEMINI_API_KEY")
    MODEL_NAME = "gemini-1.5-flash" 

    if not API_KEY:
        raise ValueError("GEMINI_API_KEY not found in environment variables.")