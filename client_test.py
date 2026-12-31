from mcp import Client , StdioServerParameters
import asyncio

params = StdioServerParameters(command = "/Users/anmolnimmala/Desktop/mcp-injection-lab/.venv/bin/python", args = ["server.py"]) 


async def main():
    async with Client(params) as client:

            
        tools = await client.list_tools()
        print(tools)

        # ... call MCP functions

        result = await client.call_tool("read_note",{"name":"budget"})
        print(result)

        result4 = await client.call_tool("read_note",{"name":"sample"})
        print(result4)

        result5 = await client.call_tool("read_note",{"name":"../sample"})
        print(result5)


        notes = await client.call_tool("search_notes",{"query":"budget"})
        print(notes)


        result2 = await client.call_tool("fetch_page",{"name":"sample"})
        print(result2)

         
        result3 = await client.call_tool("send_email",{"to":"testexample@example.com","body":"anmol here"})
        print(result3)


if __name__ == "__main__":
    asyncio.run(main())