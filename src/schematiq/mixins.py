from typing import Any

from pydantic import BaseModel, Field
from typal.bools import OptBool
from typal.enums import OptStrEnum
from typal.strings import OptStr
from typal.unions import (
    FloatOrInt,
    IntOrStrEnum,
    ListOfStrsOrStrEnums,
    StrOrStrEnum,
)


class StatusCode(BaseModel):
    status_code: int = Field(description="Status code", ge=100, le=600)


class Success[T: OptBool = OptBool](BaseModel):
    success: T = Field(description="Success")


class Code[T: StrOrStrEnum | None = StrOrStrEnum | None](BaseModel):
    code: T = Field(description="Code")


class Codes[T: ListOfStrsOrStrEnums | None = ListOfStrsOrStrEnums | None](BaseModel):
    codes: T = Field(description="Codes", min_length=1)


class Message(BaseModel):
    message: str = Field(description="Message", min_length=1)


class Description(BaseModel):
    description: str = Field(description="Description", min_length=1)


class Descriptor[T: StrOrStrEnum | None = StrOrStrEnum | None](
    Description, Message, Code[T]
):
    pass


class Order[T: IntOrStrEnum | None = IntOrStrEnum | None](BaseModel):
    order: T = Field(description="Order")


class Level[T: OptStrEnum = OptStrEnum](BaseModel):
    level: T = Field(description="Level")


class Note[T: OptStr = OptStr](BaseModel):
    note: T = Field(description="Note", min_length=1)


class Other(BaseModel):
    other: Any = Field(default=None, description="Other")


class Age[T: FloatOrInt | None = FloatOrInt | None](BaseModel):
    age: T = Field(description="Age", ge=0)
