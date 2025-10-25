import asyncio
import uvicorn

from a2a_module import A2AModule
from agent_executor import JokeWriterAgentExecutor
from joke_writer_agent import JokeWriterAgent

async def main():
    hostname = "localhost"
    port = 8082
    executor = JokeWriterAgentExecutor(JokeWriterAgent())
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
