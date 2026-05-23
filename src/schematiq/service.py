from pydantic import BaseModel, Field
from typal.unions import SeqOfStrsOrStrEnums, StrOrStrEnum


class SimpleServiceKey[T: StrOrStrEnum | None = StrOrStrEnum | None](BaseModel):
    key: T = Field(description="Service Key")


class FullServiceKey[T: StrOrStrEnum | None = StrOrStrEnum | None](BaseModel):
    service_key: T = Field(description="Service Key")


class SimpleServiceKeys[T: SeqOfStrsOrStrEnums | None = SeqOfStrsOrStrEnums | None](
    BaseModel
):
    keys: T = Field(description="Service Keys", min_length=1)


class FullServiceKeys[T: SeqOfStrsOrStrEnums | None = SeqOfStrsOrStrEnums | None](
    BaseModel
):
    service_keys: T = Field(description="Service Keys", min_length=1)


class SimpleServiceName[T: StrOrStrEnum | None = StrOrStrEnum | None](BaseModel):
    name: T = Field(description="Service Name")


class FullServiceName[T: StrOrStrEnum | None = StrOrStrEnum | None](BaseModel):
    service_name: T = Field(description="Service Name")


class SimpleServiceNames[T: SeqOfStrsOrStrEnums | None = SeqOfStrsOrStrEnums | None](
    BaseModel
):
    names: T = Field(description="Service Names", min_length=1)


class FullServiceNames[T: SeqOfStrsOrStrEnums | None = SeqOfStrsOrStrEnums | None](
    BaseModel
):
    service_names: T = Field(description="Service Names", min_length=1)
