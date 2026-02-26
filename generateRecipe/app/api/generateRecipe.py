from google import genai
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path='C:\\Users\\SeanLee\\Downloads\\axium\\test1\\apidetails.env') # This loads the variables from .env
api_key = os.getenv("API_KEY")

class generatejson:
    def __init__(self, api_key):
        self.api_key = api_key
        self.model = "gemini-3-flash-preview"
        self.client = genai.Client(api_key=api_key)

    def generate_content(self, contents):
        response = self.client.models.generate_content(
            model=self.model,
            contents=contents,
        )
        return response