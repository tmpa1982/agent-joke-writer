from a2a.server.agent_execution import AgentExecutor, RequestContext
from a2a.server.events import EventQueue
from a2a.utils import new_agent_text_message

from joke_writer_agent import JokeWriterAgent

class JokeWriterAgentExecutor(AgentExecutor):
    def __init__(self, agent: JokeWriterAgent):
        self.agent = agent

    async def execute(self, request_context: RequestContext, event_queue: EventQueue) -> None:
        joke = await self.agent.invoke(request_context.get_user_input())
        response = new_agent_text_message(joke)
        await event_queue.enqueue_event(response)

    async def cancel(self, context: RequestContext, event_queue: EventQueue) -> None:
        raise Exception('cancel not supported')
