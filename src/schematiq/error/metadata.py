from typing import Any

from pydantic import BaseModel, Field
from typal.strings import SeqOfStrs


class ErrorMetadata(BaseModel):
    details: Any = Field(default=None, description="Details")
    traceback: SeqOfStrs | None = Field(
        default=None, description="Traceback", min_length=1
    )


class ErrorMetadataMixin(BaseModel):
    metadata: ErrorMetadata = Field(
        default_factory=ErrorMetadata, description="Error's Metadata"
    )
