### automatio_read
reads one web page through Automatio and returns its title and main text as markdown.
use when the user asks for Automatio, or when other ways of reading a page fail.
needs AUTOMATIO_API_KEY; each call costs credits.
args: `url`
usage:
~~~json
{
    "thoughts": ["read the page from the search result"],
    "tool_name": "automatio_read",
    "tool_args": {
        "url": "https://example.com"
    }
}
~~~
