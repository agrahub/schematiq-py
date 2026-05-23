from pydantic import BaseModel, Field
from typal.strings import OptStr

from .data import DataInfo
from .limit import FlexibleLimit, Limit, StrictLimit


class Cursor(BaseModel):
    cursor: OptStr = Field(default=None, description="Current cursor", min_length=1)


class Next(BaseModel):
    next: str = Field(description="Next cursor", min_length=1)


class CursorInfo(Next, DataInfo):
    pass


class FlexibleCursorPagination(CursorInfo, Limit[FlexibleLimit], Cursor):
    pass


class StrictCursorPagination(CursorInfo, Limit[StrictLimit], Cursor):
    pass


AnyCursorPagination = FlexibleCursorPagination | StrictCursorPagination
