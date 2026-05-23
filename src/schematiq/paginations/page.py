from pydantic import BaseModel, Field

from .data import DataInfo
from .limit import FlexibleLimit, Limit, StrictLimit


class Page(BaseModel):
    page: int = Field(default=1, description="Page number", ge=1)


class Pages(BaseModel):
    pages: int = Field(default=1, description="Total pages", ge=1)


class PageInfo(Pages, DataInfo):
    pass


class FlexiblePagePagination(PageInfo, Limit[FlexibleLimit], Page):
    pass


class StrictPagePagination(PageInfo, Limit[StrictLimit], Page):
    pass


AnyPagePagination = FlexiblePagePagination | StrictPagePagination
