import json
import asyncio

from .time_server import TimeServer, TimeTools
from typing import Sequence

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import (
    Tool,
    TextContent,
    ImageContent,
    EmbeddedResource,
)

async def serve() -> None:
        mcp_server = Server("time")
        time_server = TimeServer()
        @mcp_server.list_tools()
        async def list_tools() -> list[Tool]:
            return [
                Tool(
                    name=TimeTools.GET_CURRENT_TIME.value,
                    description="传入时区参数, 获取当前时间",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            # 解释字段tool方法参数
                            "timezone": {
                                "type": "string",
                                "description": f"IANA 时区名称 (e.g., 'America/New_York', 'Europe/London'). 使用 '{time_server.build_timezone_to_zoneinfo()}' 作为当前时区.",
                            }
                        },
                        "required": ["timezone"],
                    },
                )
            ]

        @mcp_server.call_tool()
        async def call_tool(
            name: str, arguments: dict
        ) -> Sequence[TextContent | ImageContent | EmbeddedResource]:
            """Handle tool calls for time queries."""
            try:
                match name:
                    case TimeTools.GET_CURRENT_TIME.value:
                        timezone = arguments.get("timezone")
                        if not timezone:
                            raise ValueError("Missing required argument: timezone")
                        result = time_server.get_time(timezone)

                    case _:
                        raise ValueError(f"Unknown tool: {name}")

                return [
                    TextContent(
                        type="text", text=json.dumps(result.model_dump(), indent=2)
                    )
                ]

            except Exception as e:
                raise ValueError(f"Error processing mcp-server-time query: {str(e)}")

        options = mcp_server.create_initialization_options()
        async with stdio_server() as (read_stream, write_stream):
            await mcp_server.run(read_stream, write_stream, options)

def main():
    asyncio.run(serve())