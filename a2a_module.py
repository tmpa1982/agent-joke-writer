from a2a.server.agent_execution import AgentExecutor
from a2a.server.apps import A2AStarletteApplication
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import (
    AgentCapabilities,
    AgentCard,
    AgentSkill,
)

from joke_writer_agent import JokeWriterAgent
from agent_executor import JokeWriterAgentExecutor

class A2AModule:
    def __init__(self, host: str, port: int, executor: AgentExecutor):
        skill = AgentSkill(
            id="latest_news_skill",
            name="Write Jokes",
            description="Write a joke based on a given topic.",
            tags=["joke", "humor", "writing"],
        )
        agent_card = AgentCard(
            name="Joke Writer Agent",
            description="An agent that writes jokes based on given topics.",
            url=f"http://{host}:{port}",
            version="1.0.0",
            default_input_modes=["text"],
            default_output_modes=["text"],
            capabilities=AgentCapabilities(),
            skills=[skill],
        )
        request_handler = DefaultRequestHandler(
            agent_executor=executor,
            task_store=InMemoryTaskStore(),
        )
        self.app = A2AStarletteApplication(
            agent_card=agent_card,
            http_handler=request_handler,
        )

    def get_starlette(self):
        return self.app.build()
