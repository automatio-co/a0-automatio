# Automatio Web for Agent Zero

Two tools for [Agent Zero](https://github.com/agent0ai/agent-zero), through the [Automatio](https://automatio.ai) API. The built-in search stays the default.

| Tool | What it does |
|------|--------------|
| `automatio_search` | Search the web |
| `automatio_read` | Read one page as Markdown |

## Install

In Agent Zero, open Plugins and install **Automatio Web** from the Plugin Hub, or clone this repository to `usr/plugins/automatio_web`.

Make a key at https://automatio.ai/integrations?tab=api-keys and put it in the plugin's settings, or set `AUTOMATIO_API_KEY` in Secrets. Then ask: "Search with Automatio for the newest Python release and read the first page".

## What is sent and what it costs

Search queries and page addresses go to `automatio.ai` with your key. Calls are paid in Automatio credits. A new account has 1,000 free credits, no card. Paid plans start at $18 a month. No other network calls.

Support: support@automatio.ai. License: MIT.
