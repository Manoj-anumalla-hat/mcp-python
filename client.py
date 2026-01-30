import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():
    params = StdioServerParameters(
        command="python3",
        args=["server.py"]
    )

    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            status = await session.call_tool("git_status", {})
            print(status.content[0].text)

            commits = await session.call_tool("git_commits", {"limit": 3})
            print(commits.content[0].text)


asyncio.run(main())