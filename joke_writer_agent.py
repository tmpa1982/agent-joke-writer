import logging

from openai import OpenAI

class JokeWriterAgent:
    __endpoint = "https://tmpa-ai-foundry.services.ai.azure.com/openai/v1/"

    def __init__(self, api_key: str, model_name: str):
        self.client = OpenAI(
            base_url=self.__endpoint,
            api_key=api_key,
        )
        self.model_name = model_name

    async def invoke(self, message: str) -> str:
        logging.info(f"JokeWriterAgent received message: {message}")
        completion = self.client.chat.completions.create(
            model=self.model_name,
            messages=[
                {
                    "role": "system",
                    "content": "You are a hilarious joke writer. Provide funny and witty jokes based on the user's prompt.",
                },
                {
                    "role": "user",
                    "content": message,
                }
            ],
        )

        response = completion.choices[0].message.content
        logging.info(f"JokeWriterAgent response: {response}")
        return response
