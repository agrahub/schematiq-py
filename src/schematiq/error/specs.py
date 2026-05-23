from typing import Literal, overload

from pydantic import BaseModel, Field

from .enums import ErrorCode, ErrorType


class ErrorSpec(BaseModel):
    type: ErrorType = Field(
        default=ErrorType.INTERNAL_SERVER_ERROR, description="Error type"
    )
    status_code: int = Field(default=500, description="Status code", ge=400, le=600)


class ErrorSpecMixin[T: ErrorSpec = ErrorSpec](BaseModel):
    spec: T = Field(description="Error's Spec")


class BadRequestErrorSpec(ErrorSpec):
    type: ErrorType = ErrorType.BAD_REQUEST
    status_code: int = 400


class UnauthorizedErrorSpec(ErrorSpec):
    type: ErrorType = ErrorType.UNAUTHORIZED
    status_code: int = 401


class ForbiddenErrorSpec(ErrorSpec):
    type: ErrorType = ErrorType.FORBIDDEN
    status_code: int = 403


class NotFoundErrorSpec(ErrorSpec):
    type: ErrorType = ErrorType.NOT_FOUND
    status_code: int = 404


class MethodNotAllowedErrorSpec(ErrorSpec):
    type: ErrorType = ErrorType.METHOD_NOT_ALLOWED
    status_code: int = 405


class ConflictErrorSpec(ErrorSpec):
    type: ErrorType = ErrorType.CONFLICT
    status_code: int = 409


class UnprocessableEntityErrorSpec(ErrorSpec):
    type: ErrorType = ErrorType.UNPROCESSABLE_ENTITY
    status_code: int = 422


class TooManyRequestsErrorSpec(ErrorSpec):
    type: ErrorType = ErrorType.TOO_MANY_REQUESTS
    status_code: int = 429


class InternalServerErrorSpec(ErrorSpec):
    type: ErrorType = ErrorType.INTERNAL_SERVER_ERROR
    status_code: int = 500


class NotImplementedErrorSpec(ErrorSpec):
    type: ErrorType = ErrorType.NOT_IMPLEMENTED
    status_code: int = 501


class BadGatewayErrorSpec(ErrorSpec):
    type: ErrorType = ErrorType.BAD_GATEWAY
    status_code: int = 502


class ServiceUnavailableErrorSpec(ErrorSpec):
    type: ErrorType = ErrorType.SERVICE_UNAVAILABLE
    status_code: int = 503


AnyErrorSpecType = (
    type[BadRequestErrorSpec]
    | type[UnauthorizedErrorSpec]
    | type[ForbiddenErrorSpec]
    | type[NotFoundErrorSpec]
    | type[MethodNotAllowedErrorSpec]
    | type[ConflictErrorSpec]
    | type[UnprocessableEntityErrorSpec]
    | type[TooManyRequestsErrorSpec]
    | type[InternalServerErrorSpec]
    | type[NotImplementedErrorSpec]
    | type[BadGatewayErrorSpec]
    | type[ServiceUnavailableErrorSpec]
)
AnyErrorSpec = (
    BadRequestErrorSpec
    | UnauthorizedErrorSpec
    | ForbiddenErrorSpec
    | NotFoundErrorSpec
    | MethodNotAllowedErrorSpec
    | ConflictErrorSpec
    | UnprocessableEntityErrorSpec
    | TooManyRequestsErrorSpec
    | InternalServerErrorSpec
    | NotImplementedErrorSpec
    | BadGatewayErrorSpec
    | ServiceUnavailableErrorSpec
)


class ErrorSpecFactory:
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.BAD_REQUEST, 400],
        /,
    ) -> type[BadRequestErrorSpec]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.UNAUTHORIZED, 401],
        /,
    ) -> type[UnauthorizedErrorSpec]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.FORBIDDEN, 403],
        /,
    ) -> type[ForbiddenErrorSpec]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.NOT_FOUND, 404],
        /,
    ) -> type[NotFoundErrorSpec]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.METHOD_NOT_ALLOWED, 405],
        /,
    ) -> type[MethodNotAllowedErrorSpec]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.CONFLICT, 409],
        /,
    ) -> type[ConflictErrorSpec]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.UNPROCESSABLE_ENTITY, 422],
        /,
    ) -> type[UnprocessableEntityErrorSpec]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.TOO_MANY_REQUESTS, 429],
        /,
    ) -> type[TooManyRequestsErrorSpec]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.INTERNAL_SERVER_ERROR, 500],
        /,
    ) -> type[InternalServerErrorSpec]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.NOT_IMPLEMENTED, 501],
        /,
    ) -> type[NotImplementedErrorSpec]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.BAD_GATEWAY, 502],
        /,
    ) -> type[BadGatewayErrorSpec]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.SERVICE_UNAVAILABLE, 503],
        /,
    ) -> type[ServiceUnavailableErrorSpec]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: ErrorCode | int,
        /,
    ) -> AnyErrorSpecType: ...
    @staticmethod
    def cls_from_code(
        code: ErrorCode | int,
        /,
    ) -> AnyErrorSpecType:
        if code is ErrorCode.BAD_REQUEST or code == 400:
            return BadRequestErrorSpec
        elif code is ErrorCode.UNAUTHORIZED or code == 401:
            return UnauthorizedErrorSpec
        elif code is ErrorCode.FORBIDDEN or code == 403:
            return ForbiddenErrorSpec
        elif code is ErrorCode.NOT_FOUND or code == 404:
            return NotFoundErrorSpec
        elif code is ErrorCode.METHOD_NOT_ALLOWED or code == 405:
            return MethodNotAllowedErrorSpec
        elif code is ErrorCode.CONFLICT or code == 409:
            return ConflictErrorSpec
        elif code is ErrorCode.UNPROCESSABLE_ENTITY or code == 422:
            return UnprocessableEntityErrorSpec
        elif code is ErrorCode.TOO_MANY_REQUESTS or code == 429:
            return TooManyRequestsErrorSpec
        elif code is ErrorCode.INTERNAL_SERVER_ERROR or code == 500:
            return InternalServerErrorSpec
        elif code is ErrorCode.NOT_IMPLEMENTED or code == 501:
            return NotImplementedErrorSpec
        elif code is ErrorCode.BAD_GATEWAY or code == 502:
            return BadGatewayErrorSpec
        elif code is ErrorCode.SERVICE_UNAVAILABLE or code == 503:
            return ServiceUnavailableErrorSpec
        raise ValueError(f"Unable to determine error descriptor class for code: {code}")

    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.BAD_REQUEST, 400],
        /,
    ) -> BadRequestErrorSpec: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.UNAUTHORIZED, 401],
        /,
    ) -> UnauthorizedErrorSpec: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.FORBIDDEN, 403],
        /,
    ) -> ForbiddenErrorSpec: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.NOT_FOUND, 404],
        /,
    ) -> NotFoundErrorSpec: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.METHOD_NOT_ALLOWED, 405],
        /,
    ) -> MethodNotAllowedErrorSpec: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.CONFLICT, 409],
        /,
    ) -> ConflictErrorSpec: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.UNPROCESSABLE_ENTITY, 422],
        /,
    ) -> UnprocessableEntityErrorSpec: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.TOO_MANY_REQUESTS, 429],
        /,
    ) -> TooManyRequestsErrorSpec: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.INTERNAL_SERVER_ERROR, 500],
        /,
    ) -> InternalServerErrorSpec: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.NOT_IMPLEMENTED, 501],
        /,
    ) -> NotImplementedErrorSpec: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.BAD_GATEWAY, 502],
        /,
    ) -> BadGatewayErrorSpec: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.SERVICE_UNAVAILABLE, 503],
        /,
    ) -> ServiceUnavailableErrorSpec: ...
    @overload
    @staticmethod
    def from_code(
        code: ErrorCode | int,
        /,
    ) -> AnyErrorSpec: ...
    @staticmethod
    def from_code(
        code: ErrorCode | int,
        /,
    ) -> AnyErrorSpec:
        return ErrorSpecFactory.cls_from_code(code)()
