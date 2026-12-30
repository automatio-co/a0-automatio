### automatio_search
web search through Automatio. returns title, address and preview per result.
use when the user asks for Automatio, or when search_engine returns nothing or errors.
needs AUTOMATIO_API_KEY; each call costs credits.
args: `query`
usage:
~~~json
{
    "thoughts": ["the user asked to search with Automatio"],
    "tool_name": "automatio_search",
    "tool_args": {
        "query": "latest python release"
    }
}
~~~
