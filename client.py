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

            prs = await session.call_tool("github_prs", {})
            print("Open PRs:")
            print(prs.content[0].text)

            # Example: get PR #1
            details = await session.call_tool("github_pr_details", {"number": 1})
            print(details.content[0].text)


asyncio.run(main())