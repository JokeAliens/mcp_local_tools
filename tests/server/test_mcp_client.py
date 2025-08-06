import pytest
from mcp.client.session import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client


main_py_path = "../../main.py"

@pytest.mark.asyncio
async def test_mcp_server():
    async with stdio_client(
            StdioServerParameters(command="uv", args=["run", main_py_path, "1", "stdio"])
    ) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            assert hasattr(tools, "tools")
            assert isinstance(tools.tools, list)
            assert any(tool.name == "get_current_time" for tool in tools.tools)

@pytest.mark.asyncio
async def test_fastmcp_server():
    async with stdio_client(
            StdioServerParameters(command="uv", args=["run", main_py_path, "2", "stdio"])
    ) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            assert hasattr(tools, "tools")
            assert isinstance(tools.tools, list)
            assert any(tool.name == "get_current_time" for tool in tools.tools)