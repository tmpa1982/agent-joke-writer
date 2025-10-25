class JokeWriterAgent:
    def __init__(self):
        pass

    async def invoke(self, topic: str) -> str:
        return f"Here's a joke about {topic}!"
