import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

class ModelInterface:
    def __init__(self, model_name: str = "gpt-4o-mini"):
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables")
        self.client = OpenAI(api_key=api_key)
        self.model_name = model_name

    def chat(self, system_prompt: str, user_prompt: str, temperature: float = 0.3) -> str:
        """
        Send a prompt to OpenAI and return the response text.
        """
        response = self.client.chat.completions.create(
            model=self.model_name,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=temperature
        )
        return response.choices[0].message.content
