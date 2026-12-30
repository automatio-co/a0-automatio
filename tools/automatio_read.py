from helpers import plugins
from helpers.tool import Response, Tool

from usr.plugins.automatio_web.helpers import client


class AutomatioRead(Tool):
    async def execute(self, url="", **kwargs):
        if not url:
            return Response(message="Error: no url provided", break_loop=False)
        config = plugins.get_plugin_config("automatio_web", agent=self.agent) or {}
        try:
            data = await client.call("web_read_url", {"url": url}, client.resolve_key(self.agent, config))
            message = client.format_page(data)
        except client.AutomatioError as error:
            message = str(error)
        await self.agent.handle_intervention(message)
        return Response(message=message, break_loop=False)
