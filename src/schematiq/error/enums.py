from enum import StrEnum

from pydantic import BaseModel, Field
from typal.collections import Seq
from typal.strings import ManyStrs


class ErrorType(StrEnum):
    BAD_REQUEST = "client.bad_request"
    UNAUTHORIZED = "client.unauthorized"
    FORBIDDEN = "client.forbidden"
    NOT_FOUND = "client.not_found"
    CONFLICT = "client.conflict"
    METHOD_NOT_ALLOWED = "client.method_not_allowed"
    UNPROCESSABLE_ENTITY = "client.unprocessable_entity"
    TOO_MANY_REQUESTS = "client.too_many_requests"
    INTERNAL_SERVER_ERROR = "server.internal_server_error"
    NOT_IMPLEMENTED = "server.not_implemented"
    BAD_GATEWAY = "server.bad_gateway"
    SERVICE_UNAVAILABLE = "server.service_unavailable"

    @classmethod
    def choices(cls) -> ManyStrs:
        return tuple(choice.value for choice in cls)


class SimpleErrorTypeMixin[T: ErrorType | None = ErrorType | None](BaseModel):
    type: T = Field(description="Error's Type")


class FullErrorTypeMixin[T: ErrorType | None = ErrorType | None](BaseModel):
    error_type: T = Field(description="Error's Type")


ListOfErrorTypes = list[ErrorType]
SeqOfErrorTypes = Seq[ErrorType]


class SimpleErrorTypesMixin[T: SeqOfErrorTypes | None = SeqOfErrorTypes | None](
    BaseModel
):
    types: T = Field(description="Error's Types", min_length=1)


class FullErrorTypesMixin[T: SeqOfErrorTypes | None = SeqOfErrorTypes | None](
    BaseModel
):
    error_types: T = Field(description="Error's Types", min_length=1)


class ErrorCode(StrEnum):
    BAD_REQUEST = "CLI-BDR"
    UNAUTHORIZED = "CLI-ATH"
    FORBIDDEN = "CLI-FBD"
    NOT_FOUND = "CLI-NTF"
    METHOD_NOT_ALLOWED = "CLI-MNA"
    CONFLICT = "CLI-CFL"
    UNPROCESSABLE_ENTITY = "CLI-UPE"
    TOO_MANY_REQUESTS = "CLI-TMR"
    INTERNAL_SERVER_ERROR = "SRV-ISE"
    NOT_IMPLEMENTED = "SRV-NIM"
    BAD_GATEWAY = "SRV-BDG"
    SERVICE_UNAVAILABLE = "SRV-SUN"

    @classmethod
    def choices(cls) -> ManyStrs:
        return tuple(choice.value for choice in cls)
