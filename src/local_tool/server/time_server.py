from enum import Enum
from typing import Sequence
from pydantic import BaseModel

from datetime import datetime
from zoneinfo import ZoneInfo
from tzlocal import get_localzone_name


class TimeTools(str, Enum):
    GET_CURRENT_TIME = "get_current_time"


class TimeInfo(BaseModel):
    source_tz: str
    time: str
    target_tz_list: list[str]


class TimeServer:
    def build_timezone_to_zoneinfo(timezone_str: str | None = None) -> str:
        if timezone_str:
            return str(ZoneInfo(get_localzone_name()))
        else:
            str(ZoneInfo(timezone_str))

    def get_timezone(self, timezone_name: str) -> ZoneInfo:
        try:
            return ZoneInfo(timezone_name)
        except Exception as e:
            raise e

    def get_time(self, timezone_name: str):
        timezone = self.get_timezone(timezone_name)
        current_time = datetime.now(timezone)
        return TimeInfo(
            source_tz=timezone_name,
            time=current_time.isoformat(timespec="seconds"),
            target_tz_list=[str(timezone)],
        )
