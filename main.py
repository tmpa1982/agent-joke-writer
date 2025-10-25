import asyncio
from dotenv import load_dotenv
import logging
import os
import uvicorn

from a2a_module import A2AModule
from agent_executor import JokeWriterAgentExecutor
from joke_writer_agent import JokeWriterAgent

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

async def main():
    api_key = os.getenv("AZURE_OPENAI_API_KEY")
    if not api_key:
        raise ValueError("Please set the AZURE_OPENAI_API_KEY environment variable.")
    model_name = "gpt-5-mini"

    hostname = "localhost"
    port = 8082
    agent = JokeWriterAgent(api_key=api_key, model_name=model_name)
    executor = JokeWriterAgentExecutor(agent)
    a2a = A2AModule(
        host=hostname,
        port=port,
        executor=executor,
    )

    config = uvicorn.Config(app=a2a.get_starlette(), host=hostname, port=port, loop="asyncio")
    server = uvicorn.Server(config)
    await server.serve()

if __name__ == "__main__":
    asyncio.run(main())
