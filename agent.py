from mcp import Client,StdioServerParameters
import asyncio 
import json
import ollama

agent = StdioServerParameters(command = "/Users/anmolnimmala/Desktop/mcp-injection-lab/.venv/bin/python",args=["server.py"])

async def main():
    async with Client(agent) as client:
        
        tools = await client.list_tools()
        print(tools)

        converted = []

        for tool in tools.tools:
            entry = {
                "type": "function",
                "function": {
                    "name": tool.name,
                    "description": tool.description,
                    "parameters": tool.input_schema,
                },
            }

            converted.append(entry)


        messages = [
            {"role":"user",
                "content":"What does welcome.md say?"
            }
        ]

        async with ollama.AsyncClient() as model_client:


            rounds = 0 

            while rounds < 5: 
                print(f"This is round number {rounds}")  
                response = await model_client.chat(
                    model = "llama3.2:3b",
                    messages = messages,
                    tools = converted
                )

                
                tool_calls = response.message.tool_calls
                messages.append(response.message)
            
                if not tool_calls:
                    break

                for i in tool_calls:

                    name = i.function.name
                    args = i.function.arguments

                    response2 = await client.call_tool(name,args)
                    print(response2.content[0].text)
                    messages.append({
                        "role":"tool",
                        "content":response2.content[0].text,
                        "tool_name":name
                    })
            
                

                rounds += 1

            if not response.message.tool_calls:
                print(response.message.content)
            else:
                print("Tool Limit reached!")




if __name__ == "__main__":
    asyncio.run(main())