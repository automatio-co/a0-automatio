"""Runs both tools with Agent Zero's own Tool base class and plugin config, against a faked API."""

import asyncio
import os
import sys

sys.path.insert(0, "/a0")

import httpx  # noqa: E402

from helpers import plugins  # noqa: E402
from usr.plugins.automatio_web.helpers import client  # noqa: E402
from usr.plugins.automatio_web.tools.automatio_read import AutomatioRead  # noqa: E402
from usr.plugins.automatio_web.tools.automatio_search import AutomatioSearch  # noqa: E402

real_call = client.call


def handler(request: httpx.Request) -> httpx.Response:
    if request.url.path.endswith("web_search"):
        data = {"results": [{"title": "Fake", "url": "https://example.com/", "description": "d"}]}
    else:
        data = {"title": "Fake page", "content": "body"}
    return httpx.Response(200, json={"success": True, "data": data})


async def call(tool, body, key, transport=None):
    return await real_call(tool, body, key, transport=httpx.MockTransport(handler))


class Context:
    id = "ci"

    def get_data(self, *_):
        return None


class Config:
    profile = ""


class Agent:
    context = Context()
    config = Config()
    number = 0

    async def handle_intervention(self, *_):
        return None


async def main():
    client.call = call
    os.environ["AUTOMATIO_API_KEY"] = "test-key"
    print("found by Agent Zero:", plugins.find_plugin_dir("automatio_web"))
    for cls, args, expect in (
        (AutomatioSearch, {"query": "q"}, "Fake"),
        (AutomatioRead, {"url": "https://example.com/"}, "Fake page"),
    ):
        tool = cls(agent=Agent(), name=cls.__name__, method=None, args=args, message="", loop_data=None)
        answer = await tool.execute(**args)
        assert expect in answer.message, answer.message
        print(cls.__name__, "ok")


asyncio.run(main())
