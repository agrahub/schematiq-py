from typing import Any, Literal, overload

from pydantic import BaseModel, Field
from typal.strings import OptStr, SeqOfStrs

from .descriptors import (
    BadGatewayErrorDescriptor,
    BadRequestErrorDescriptor,
    ConflictErrorDescriptor,
    ErrorDescriptor,
    ErrorDescriptorFactory,
    ErrorDescriptorMixin,
    ForbiddenErrorDescriptor,
    InternalServerErrorDescriptor,
    MethodNotAllowedErrorDescriptor,
    NotFoundErrorDescriptor,
    NotImplementedErrorDescriptor,
    ServiceUnavailableErrorDescriptor,
    TooManyRequestsErrorDescriptor,
    UnauthorizedErrorDescriptor,
    UnprocessableEntityErrorDescriptor,
)
from .enums import ErrorCode
from .metadata import ErrorMetadata, ErrorMetadataMixin
from .specs import (
    BadGatewayErrorSpec,
    BadRequestErrorSpec,
    ConflictErrorSpec,
    ErrorSpec,
    ErrorSpecFactory,
    ErrorSpecMixin,
    ForbiddenErrorSpec,
    InternalServerErrorSpec,
    MethodNotAllowedErrorSpec,
    NotFoundErrorSpec,
    NotImplementedErrorSpec,
    ServiceUnavailableErrorSpec,
    TooManyRequestsErrorSpec,
    UnauthorizedErrorSpec,
    UnprocessableEntityErrorSpec,
)


class Error[S: ErrorSpec, D: ErrorDescriptor](
    ErrorMetadataMixin,
    ErrorDescriptorMixin[D],
    ErrorSpecMixin[S],
):
    pass


class BadRequestError(Error[BadRequestErrorSpec, BadRequestErrorDescriptor]):
    spec: BadRequestErrorSpec = Field(
        default_factory=BadRequestErrorSpec,
        description="Bad request error spec",
    )
    descriptor: BadRequestErrorDescriptor = Field(
        default_factory=BadRequestErrorDescriptor,
        description="Bad request error descriptor",
    )


class UnauthorizedError(Error[UnauthorizedErrorSpec, UnauthorizedErrorDescriptor]):
    spec: UnauthorizedErrorSpec = Field(
        default_factory=UnauthorizedErrorSpec,
        description="Unauthorized error spec",
    )
    descriptor: UnauthorizedErrorDescriptor = Field(
        default_factory=UnauthorizedErrorDescriptor,
        description="Unauthorized error descriptor",
    )


class ForbiddenError(Error[ForbiddenErrorSpec, ForbiddenErrorDescriptor]):
    spec: ForbiddenErrorSpec = Field(
        default_factory=ForbiddenErrorSpec,
        description="Forbidden error spec",
    )
    descriptor: ForbiddenErrorDescriptor = Field(
        default_factory=ForbiddenErrorDescriptor,
        description="Forbidden error descriptor",
    )


class NotFoundError(Error[NotFoundErrorSpec, NotFoundErrorDescriptor]):
    spec: NotFoundErrorSpec = Field(
        default_factory=NotFoundErrorSpec,
        description="Not found error spec",
    )
    descriptor: NotFoundErrorDescriptor = Field(
        default_factory=NotFoundErrorDescriptor,
        description="Not found error descriptor",
    )


class MethodNotAllowedError(
    Error[MethodNotAllowedErrorSpec, MethodNotAllowedErrorDescriptor]
):
    spec: MethodNotAllowedErrorSpec = Field(
        default_factory=MethodNotAllowedErrorSpec,
        description="Method not allowed error spec",
    )
    descriptor: MethodNotAllowedErrorDescriptor = Field(
        default_factory=MethodNotAllowedErrorDescriptor,
        description="Method not allowed error descriptor",
    )


class ConflictError(Error[ConflictErrorSpec, ConflictErrorDescriptor]):
    spec: ConflictErrorSpec = Field(
        default_factory=ConflictErrorSpec,
        description="Conflict error spec",
    )
    descriptor: ConflictErrorDescriptor = Field(
        default_factory=ConflictErrorDescriptor,
        description="Conflict error descriptor",
    )


class UnprocessableEntityError(
    Error[UnprocessableEntityErrorSpec, UnprocessableEntityErrorDescriptor]
):
    spec: UnprocessableEntityErrorSpec = Field(
        default_factory=UnprocessableEntityErrorSpec,
        description="Unprocessable entity error spec",
    )
    descriptor: UnprocessableEntityErrorDescriptor = Field(
        default_factory=UnprocessableEntityErrorDescriptor,
        description="Unprocessable entity error descriptor",
    )


class TooManyRequestsError(
    Error[TooManyRequestsErrorSpec, TooManyRequestsErrorDescriptor]
):
    spec: TooManyRequestsErrorSpec = Field(
        default_factory=TooManyRequestsErrorSpec,
        description="Too many requests error spec",
    )
    descriptor: TooManyRequestsErrorDescriptor = Field(
        default_factory=TooManyRequestsErrorDescriptor,
        description="Too many requests error descriptor",
    )


class InternalServerError(
    Error[InternalServerErrorSpec, InternalServerErrorDescriptor]
):
    spec: InternalServerErrorSpec = Field(
        default_factory=InternalServerErrorSpec,
        description="Internal server error spec",
    )
    descriptor: InternalServerErrorDescriptor = Field(
        default_factory=InternalServerErrorDescriptor,
        description="Internal server error descriptor",
    )


class NotImplementedError(
    Error[NotImplementedErrorSpec, NotImplementedErrorDescriptor]
):
    spec: NotImplementedErrorSpec = Field(
        default_factory=NotImplementedErrorSpec,
        description="Not implemented error spec",
    )
    descriptor: NotImplementedErrorDescriptor = Field(
        default_factory=NotImplementedErrorDescriptor,
        description="Not implemented error descriptor",
    )


class BadGatewayError(Error[BadGatewayErrorSpec, BadGatewayErrorDescriptor]):
    spec: BadGatewayErrorSpec = Field(
        default_factory=BadGatewayErrorSpec,
        description="Bad gateway error spec",
    )
    descriptor: BadGatewayErrorDescriptor = Field(
        default_factory=BadGatewayErrorDescriptor,
        description="Bad gateway error descriptor",
    )


class ServiceUnavailableError(
    Error[ServiceUnavailableErrorSpec, ServiceUnavailableErrorDescriptor]
):
    spec: ServiceUnavailableErrorSpec = Field(
        default_factory=ServiceUnavailableErrorSpec,
        description="Service unavailable error spec",
    )
    descriptor: ServiceUnavailableErrorDescriptor = Field(
        default_factory=ServiceUnavailableErrorDescriptor,
        description="Service unavailable error descriptor",
    )


AnyErrorType = (
    type[BadRequestError]
    | type[UnauthorizedError]
    | type[ForbiddenError]
    | type[NotFoundError]
    | type[MethodNotAllowedError]
    | type[ConflictError]
    | type[UnprocessableEntityError]
    | type[TooManyRequestsError]
    | type[InternalServerError]
    | type[NotImplementedError]
    | type[BadGatewayError]
    | type[ServiceUnavailableError]
)
AnyError = (
    BadRequestError
    | UnauthorizedError
    | ForbiddenError
    | NotFoundError
    | MethodNotAllowedError
    | ConflictError
    | UnprocessableEntityError
    | TooManyRequestsError
    | InternalServerError
    | NotImplementedError
    | BadGatewayError
    | ServiceUnavailableError
)


class ErrorFactory:
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.BAD_REQUEST, 400],
        /,
    ) -> type[BadRequestError]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.UNAUTHORIZED, 401],
        /,
    ) -> type[UnauthorizedError]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.FORBIDDEN, 403],
        /,
    ) -> type[ForbiddenError]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.NOT_FOUND, 404],
        /,
    ) -> type[NotFoundError]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.METHOD_NOT_ALLOWED, 405],
        /,
    ) -> type[MethodNotAllowedError]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.CONFLICT, 409],
        /,
    ) -> type[ConflictError]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.UNPROCESSABLE_ENTITY, 422],
        /,
    ) -> type[UnprocessableEntityError]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.TOO_MANY_REQUESTS, 429],
        /,
    ) -> type[TooManyRequestsError]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.INTERNAL_SERVER_ERROR, 500],
        /,
    ) -> type[InternalServerError]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.NOT_IMPLEMENTED, 501],
        /,
    ) -> type[NotImplementedError]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.BAD_GATEWAY, 502],
        /,
    ) -> type[BadGatewayError]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.SERVICE_UNAVAILABLE, 503],
        /,
    ) -> type[ServiceUnavailableError]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: ErrorCode | int,
        /,
    ) -> AnyErrorType: ...
    @staticmethod
    def cls_from_code(
        code: ErrorCode | int,
        /,
    ) -> AnyErrorType:
        if code is ErrorCode.BAD_REQUEST or code == 400:
            return BadRequestError
        elif code is ErrorCode.UNAUTHORIZED or code == 401:
            return UnauthorizedError
        elif code is ErrorCode.FORBIDDEN or code == 403:
            return ForbiddenError
        elif code is ErrorCode.NOT_FOUND or code == 404:
            return NotFoundError
        elif code is ErrorCode.METHOD_NOT_ALLOWED or code == 405:
            return MethodNotAllowedError
        elif code is ErrorCode.CONFLICT or code == 409:
            return ConflictError
        elif code is ErrorCode.UNPROCESSABLE_ENTITY or code == 422:
            return UnprocessableEntityError
        elif code is ErrorCode.TOO_MANY_REQUESTS or code == 429:
            return TooManyRequestsError
        elif code is ErrorCode.INTERNAL_SERVER_ERROR or code == 500:
            return InternalServerError
        elif code is ErrorCode.NOT_IMPLEMENTED or code == 501:
            return NotImplementedError
        elif code is ErrorCode.BAD_GATEWAY or code == 502:
            return BadGatewayError
        elif code is ErrorCode.SERVICE_UNAVAILABLE or code == 503:
            return ServiceUnavailableError
        raise ValueError(f"Unable to determine error class for code: {code}")

    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.BAD_REQUEST, 400],
        *,
        message: OptStr = None,
        description: OptStr = None,
        details: Any = None,
        traceback: SeqOfStrs | None = None,
    ) -> BadRequestError: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.UNAUTHORIZED, 401],
        *,
        message: OptStr = None,
        description: OptStr = None,
        details: Any = None,
        traceback: SeqOfStrs | None = None,
    ) -> UnauthorizedError: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.FORBIDDEN, 403],
        *,
        message: OptStr = None,
        description: OptStr = None,
        details: Any = None,
        traceback: SeqOfStrs | None = None,
    ) -> ForbiddenError: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.NOT_FOUND, 404],
        *,
        message: OptStr = None,
        description: OptStr = None,
        details: Any = None,
        traceback: SeqOfStrs | None = None,
    ) -> NotFoundError: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.METHOD_NOT_ALLOWED, 405],
        *,
        message: OptStr = None,
        description: OptStr = None,
        details: Any = None,
        traceback: SeqOfStrs | None = None,
    ) -> MethodNotAllowedError: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.CONFLICT, 409],
        *,
        message: OptStr = None,
        description: OptStr = None,
        details: Any = None,
        traceback: SeqOfStrs | None = None,
    ) -> ConflictError: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.UNPROCESSABLE_ENTITY, 422],
        *,
        message: OptStr = None,
        description: OptStr = None,
        details: Any = None,
        traceback: SeqOfStrs | None = None,
    ) -> UnprocessableEntityError: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.TOO_MANY_REQUESTS, 429],
        *,
        message: OptStr = None,
        description: OptStr = None,
        details: Any = None,
        traceback: SeqOfStrs | None = None,
    ) -> TooManyRequestsError: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.INTERNAL_SERVER_ERROR, 500],
        *,
        message: OptStr = None,
        description: OptStr = None,
        details: Any = None,
        traceback: SeqOfStrs | None = None,
    ) -> InternalServerError: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.NOT_IMPLEMENTED, 501],
        *,
        message: OptStr = None,
        description: OptStr = None,
        details: Any = None,
        traceback: SeqOfStrs | None = None,
    ) -> NotImplementedError: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.BAD_GATEWAY, 502],
        *,
        message: OptStr = None,
        description: OptStr = None,
        details: Any = None,
        traceback: SeqOfStrs | None = None,
    ) -> BadGatewayError: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.SERVICE_UNAVAILABLE, 503],
        *,
        message: OptStr = None,
        description: OptStr = None,
        details: Any = None,
        traceback: SeqOfStrs | None = None,
    ) -> ServiceUnavailableError: ...
    @overload
    @staticmethod
    def from_code(
        code: ErrorCode | int,
        *,
        message: OptStr = None,
        description: OptStr = None,
        details: Any = None,
        traceback: SeqOfStrs | None = None,
    ) -> AnyError: ...
    @staticmethod
    def from_code(
        code: ErrorCode | int,
        *,
        message: OptStr = None,
        description: OptStr = None,
        details: Any = None,
        traceback: SeqOfStrs | None = None,
    ) -> AnyError:
        return ErrorFactory.cls_from_code(code)(
            spec=ErrorSpecFactory.from_code(code),  # type: ignore
            descriptor=ErrorDescriptorFactory.from_code(
                code, message=message, description=description
            ),  # type: ignore
            metadata=ErrorMetadata(details=details, traceback=traceback),
        )


class ErrorMixin[T: AnyError | None = AnyError | None](BaseModel):
    error: T = Field(description="Error")
