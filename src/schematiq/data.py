from typing import Any, Literal

from pydantic import BaseModel, Field


class DataPair[O: Any = Any, N: Any = Any](BaseModel):
    old: O = Field(description="Old data")
    new: N = Field(description="New data")


class DataMixin[T: Any = Any](BaseModel):
    data: T = Field(description="Data")


class HealthData(BaseModel):
    status: Literal["ok"] = Field(default="ok", description="Health data")


class PingData(BaseModel):
    ping: Literal["pong"] = Field(default="pong", description="Ping data")


class CheckData(BaseModel):
    check: bool = Field(description="Check data")


class CountData(BaseModel):
    count: int = Field(default=0, description="Count data", ge=0)
