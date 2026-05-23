from typing import Annotated, Self

from pydantic import BaseModel, Field, model_validator
from typal.unions import IntOrStr

from .cursor import AnyCursorPagination
from .page import AnyPagePagination


class PageOrCursor(BaseModel):
    page_or_cursor: IntOrStr | None = Field(description="Page or Cursor")

    @model_validator(mode="after")
    def validate_page_or_cursor(self) -> Self:
        if isinstance(self.page_or_cursor, int) and self.page_or_cursor < 1:
            raise ValueError("Page or Cursor value must be >= 1")
        if isinstance(self.page_or_cursor, str) and len(self.page_or_cursor) < 1:
            raise ValueError("Page or Cursor length must be >= 1")
        return self


AnyPagination = AnyCursorPagination | AnyPagePagination


class PaginationMixin[T: AnyPagination | None = AnyPagination | None](BaseModel):
    pagination: Annotated[T, Field(..., description="Pagination")]
