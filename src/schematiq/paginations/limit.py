from typing import Annotated

from annotated_types import Ge, Le
from pydantic import BaseModel, Field

type FlexibleLimit = Annotated[int | None, Ge(1)]
type StrictLimit = Annotated[int, Ge(1), Le(1000)]

AnyLimit = FlexibleLimit | StrictLimit


class Limit[T: AnyLimit = AnyLimit](BaseModel):
    limit: T = Field(description="Limit")
