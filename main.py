
import asyncio
import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient

from app.nodes.extraction_node import extraction_node
from app.mcp_clients.client_registry import mongo_mcp, ocr_mcp
from app.workflow import state

async def main():
    print("Hello from loan-underwriter-agent!")
    await extraction_node(state=state)
    

import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient

async def test_mcp_connection():
    client = MultiServerMCPClient({
        "ocr-server": {
            "url": "http://localhost:9091/sse",
            "transport": "sse",
        }
    })

    # directly call get_tools, no context manager
    tools = await client.get_tools()
    
    print("Connected! Available tools:")
    for tool in tools:
        print(f"  - {tool.name}: {tool.description}")


if __name__ == "__main__":
#    asyncio.run( main())
    asyncio.run(test_mcp_connection())
