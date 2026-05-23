from pydantic import BaseModel, Field


class MetadataMixin[T: BaseModel | None = BaseModel | None](BaseModel):
    metadata: T = Field(description="Metadata")
