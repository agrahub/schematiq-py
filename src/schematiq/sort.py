import re
from typing import Literal, TypeGuard, overload

from pydantic import BaseModel, Field, field_validator
from typal.collections import Seq
from typal.strings import SeqOfStrs

SORT_COLUMN_REGEX = r"^(?P<name>[a-z_]+)\.(?P<order>asc|desc)$"
SORT_COLUMN_PATTERN = re.compile(SORT_COLUMN_REGEX)


class SortColumn(BaseModel):
    name: str = Field(description="Name", min_length=1)
    order: Literal["asc", "desc"] = Field(description="Order")

    @classmethod
    def from_string(cls, sort: str) -> SortColumn:
        match = SORT_COLUMN_PATTERN.match(sort)
        if not match:
            raise ValueError(f"Invalid sort format: {sort!r}")

        name = match.group("name")
        order = match.group("order")

        # if order not in ["asc", "desc"]:
        if order != "asc" and order != "desc":
            raise ValueError(f"Order must be 'asc' or 'desc', received {order}")

        return cls(name=name, order=order)

    def to_string(self) -> str:
        return f"{self.name}.{self.order}"


AnySorts = Seq[SortColumn] | SeqOfStrs


def is_sort_columns(sorts: AnySorts) -> TypeGuard[Seq[SortColumn]]:
    return all(isinstance(sort, SortColumn) for sort in sorts)


def is_sorts(sorts: AnySorts) -> TypeGuard[SeqOfStrs]:
    return all(isinstance(sort, str) for sort in sorts)


class Sorts(BaseModel):
    sorts: SeqOfStrs | None = Field(
        default=None,
        description="Column sorts. Format: '<COLUMN_NAME>.<ASC|DESC>'",
        min_length=1,
    )

    @field_validator("sorts", mode="after")
    @classmethod
    def validate_sorts_pattern(cls, value: SeqOfStrs) -> SeqOfStrs:
        for v in value:
            match = SORT_COLUMN_PATTERN.match(v)
            if not match:
                raise ValueError(f"Invalid sort column format: {v!r}")
        return value

    @classmethod
    def from_sort_columns(cls, sort_columns: Seq[SortColumn]) -> Sorts:
        return cls(sorts=[sort.to_string() for sort in sort_columns])

    @property
    def sort_columns(self) -> Seq[SortColumn] | None:
        return (
            [SortColumn.from_string(sort) for sort in self.sorts]
            if self.sorts is not None and len(self.sorts) > 0
            else None
        )


class SortColumns(BaseModel):
    sort_columns: Seq[SortColumn] | None = Field(
        default=None,
        description="List of columns to be sorted",
        min_length=1,
    )

    @classmethod
    def from_sorts(cls, sorts: SeqOfStrs) -> SortColumns:
        return cls(sort_columns=[SortColumn.from_string(sort) for sort in sorts])

    @property
    def sorts(self) -> SeqOfStrs | None:
        return (
            [sort.to_string() for sort in self.sort_columns]
            if self.sort_columns is not None and len(self.sort_columns) > 0
            else None
        )


@overload
def convert(sorts: Seq[SortColumn]) -> SeqOfStrs: ...
@overload
def convert(sorts: SeqOfStrs) -> Seq[SortColumn]: ...
def convert(sorts: AnySorts) -> AnySorts:
    if is_sort_columns(sorts):
        return [sort.to_string() for sort in sorts]
    elif is_sorts(sorts):
        return [SortColumn.from_string(sort) for sort in sorts]
    else:
        raise ValueError("Sort type is neither SortColumn nor string")
