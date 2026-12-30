from helpers import plugins
from helpers.tool import Response, Tool

from usr.plugins.automatio_web.helpers import client


class AutomatioSearch(Tool):
    async def execute(self, query="", **kwargs):
        if not query:
            return Response(message="Error: no query provided", break_loop=False)
        config = plugins.get_plugin_config("automatio_web", agent=self.agent) or {}
        try:
            data = await client.call("web_search", {"query": query}, client.resolve_key(self.agent, config))
            message = client.format_results(data)
        except client.AutomatioError as error:
            message = str(error)
        await self.agent.handle_intervention(message)
        return Response(message=message, break_loop=False)
