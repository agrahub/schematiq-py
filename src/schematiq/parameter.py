from pydantic import BaseModel, Field
from typal.strings import OptStr
from typal.unions import SeqOfStrsOrStrEnums, StrOrStrEnum

from .filter import RangeFilters
from .identity import Identifier, IdentifierMixin
from .paginations import PageOrCursor
from .paginations.limit import FlexibleLimit, Limit, StrictLimit
from .sort import SortColumns


class Ordinal[T: StrOrStrEnum = StrOrStrEnum](BaseModel):
    ordinal: T = Field(description="Ordinal")


class Search(BaseModel):
    search: OptStr = Field(default=None, description="Search string")


class UseCache(BaseModel):
    use_cache: bool = Field(default=True, description="Whether to use cache")


class IncludeURL(BaseModel):
    include_url: bool = Field(default=False, description="Whether to include URL")


class Include[T: SeqOfStrsOrStrEnums | None = SeqOfStrsOrStrEnums | None](BaseModel):
    include: T = Field(description="Included field(s)", min_length=1)


class Exclude[T: SeqOfStrsOrStrEnums | None = SeqOfStrsOrStrEnums | None](BaseModel):
    exclude: T = Field(description="Excluded field(s)", min_length=1)


class ReadSingleParameter[T: Identifier = Identifier](IdentifierMixin[T]):
    pass


class ReadOrdinalParameter[T: StrOrStrEnum = StrOrStrEnum](Ordinal[T]):
    pass


class CountParameter(Search, RangeFilters):
    pass


class ReadMultipleParameter(PageOrCursor, SortColumns, CountParameter):
    pass


class ReadUnpaginatedMultipleParameter(
    Limit[FlexibleLimit],
    ReadMultipleParameter,
):
    pass


class ReadPaginatedMultipleParameter(
    Limit[StrictLimit],
    ReadMultipleParameter,
):
    pass


class DeleteSingleParameter[T: Identifier = Identifier](IdentifierMixin[T]):
    pass
