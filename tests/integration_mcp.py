"""Protocol smoke test using the official MCP SDK."""
import asyncio
import json
import sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def check():
    params = StdioServerParameters(command=sys.executable, args=["-m", "scripts.serve_mcp"])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            assert {t.name for t in tools.tools} == {"search_catalog", "list_categories", "get_resource"}
            for name, args, expected in [
                ("search_catalog", {"query":"playwright", "environment":"MCP"}, "Playwright MCP"),
                ("list_categories", {}, "Cybersecurity"),
                ("get_resource", {"resource_id":"microsoft-playwright"}, "Playwright")
            ]:
                result = await session.call_tool(name, arguments=args)
                assert not result.is_error, result
                assert expected in json.dumps(result.model_dump(), ensure_ascii=False), result
            print("MCP stdio handshake and 3 read-only tools passed")

if __name__ == "__main__":
    asyncio.run(asyncio.wait_for(check(), timeout=30))
