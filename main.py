import sys

from src.local_tool.server.mcp_server import main as mcp_server
from src.local_tool.server.fastmcp_server import serve as fastmcp_server

if __name__ == "__main__":
    if sys.argv[1] == "1":
        mcp_server()
    else:
        fastmcp_server(sys.argv[2])
