import os

from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
DATABASE_URL = os.getenv("DATABASE_URL")

if __name__ == "__main__":
    print("Key loaded:", bool(GEMINI_API_KEY))