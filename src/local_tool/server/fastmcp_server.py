import json

from .time_server import TimeServer, TimeTools
from typing import Annotated, Optional
from pydantic import Field

from mcp.server.fastmcp import FastMCP

from mcp.types import (
    TextContent,
)


def serve(server_mode: str) -> None:
    mcp_server = FastMCP(name="time", host="0.0.0.0", port="21001")
    time_server = TimeServer()

    @mcp_server.tool(
        name=TimeTools.GET_CURRENT_TIME.value,
        description="传入时区参数, 获取当前时间",
    )
    def get_current_time(
        timezone: Annotated[
            Optional[str],
            Field(
                description=f"IANA 时区名称 (e.g., 'America/New_York', 'Europe/London'). 使用 '{time_server.build_timezone_to_zoneinfo()}' 作为当前时区."
            ),
        ] = None,
    ):
        result = time_server.get_time(timezone)
        return TextContent(type="text", text=json.dumps(result.model_dump(), indent=2))

    if "stdio" == server_mode:
        mcp_server.run(transport="stdio")
    elif "stream" == server_mode:
        mcp_server.run(transport="streamable-http")
    else:
        mcp_server.run(transport="stdio")
