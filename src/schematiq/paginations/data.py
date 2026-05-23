from pydantic import BaseModel, Field


class DataInfo(BaseModel):
    count: int = Field(default=0, description="Data count", ge=0)
    total: int = Field(default=0, description="Total data", ge=0)
