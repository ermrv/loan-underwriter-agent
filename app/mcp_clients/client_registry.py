
from app.mcp_clients.mcp_client import MCPClient

ocr_mcp = MCPClient(
    "http://localhost:8001/sse"
)

mongo_mcp = MCPClient(
    "http://localhost:8002/sse"
)