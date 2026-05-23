import traceback
from io import BytesIO
from typing import Any, Literal, overload

from fastapi import Response as FastAPIResponse
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field
from typal.collections import Seq
from typal.dicts import StrToAnyDict
from typal.strings import OptStr, SeqOfDoubleStrs
from typal.unions import BytesOrMemoryview, IntOrStr, StrOrStrEnum

from .data import CheckData, CountData, DataPair, HealthData, PingData
from .error.descriptors import (
    BadGatewayErrorDescriptor,
    BadRequestErrorDescriptor,
    ConflictErrorDescriptor,
    ErrorDescriptor,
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
from .error.enums import ErrorCode
from .mixins import Descriptor, Success
from .paginations import AnyPagination
from .payload import (
    MultipleDataPairPayload,
    MultipleDataPayload,
    NoDataPayload,
    Payload,
    SingleDataPairPayload,
    SingleDataPayload,
)
from .success.descriptors import (
    AnyDataSuccessDescriptor,
    MultipleDataPairSuccessDescriptor,
    MultipleDataSuccessDescriptor,
    NoDataSuccessDescriptor,
    SingleDataPairSuccessDescriptor,
    SingleDataSuccessDescriptor,
    SuccessDescriptor,
)
from .success.enums import SuccessCode


class BodyExtractor:
    @staticmethod
    async def async_extract(
        response: FastAPIResponse, *, raise_exc: bool = False
    ) -> tuple[bytes, FastAPIResponse]:
        """
        Extract body from a (possibly streaming) Response.
        Always returns a tuple of (raw_bytes, new_response).
        """
        response_body: bytes = b""

        if hasattr(response, "body_iterator"):  # StreamingResponse
            body_buffer = BytesIO()

            try:
                async for chunk in response.body_iterator:  # type: ignore
                    if isinstance(chunk, str):
                        body_buffer.write(chunk.encode("utf-8"))
                    elif isinstance(chunk, BytesOrMemoryview):
                        body_buffer.write(bytes(chunk))  # pyright: ignore[reportUnknownArgumentType]
                    else:
                        body_buffer.write(str(chunk).encode("utf-8"))  # pyright: ignore[reportUnknownArgumentType]

                response_body = body_buffer.getvalue()

                new_response = StreamingResponse(
                    iter([response_body]),
                    status_code=response.status_code,
                    headers=dict(response.headers),
                    media_type=response.media_type,
                    background=response.background,  # preserve background tasks
                )

            except Exception as e:
                if raise_exc:
                    raise
                print(f"Error consuming body iterator: {e}\n{traceback.format_exc()}")
                new_response = FastAPIResponse(
                    content=b"",
                    status_code=response.status_code,
                    headers=dict(response.headers),
                    media_type=response.media_type,
                )

        else:  # Normal Response
            try:
                response_body = getattr(response, "body", b"") or b""
            except Exception as e:
                if raise_exc:
                    raise
                print(f"Failed retrieving response body: {e}\n{traceback.format_exc()}")
                response_body = b""

            # No reconstruction needed
            new_response = response

        return response_body, new_response

    @staticmethod
    def sync_extract(
        response: FastAPIResponse, *, raise_exc: bool = False
    ) -> tuple[bytes, FastAPIResponse]:
        """
        Extract body for non-streaming responses in sync code.
        """
        if hasattr(response, "body_iterator"):
            raise ValueError(
                "Cannot process StreamingResponse synchronously. "
                "Use 'await async_extract()' instead."
            )

        try:
            response_body = getattr(response, "body", b"") or b""
        except Exception as e:
            if raise_exc:
                raise
            print(f"Failed retrieving response body: {e}\n{traceback.format_exc()}")
            response_body = b""

        return response_body, response


class ResponseContext(BaseModel):
    status_code: int = Field(description="Status code", ge=100, le=600)
    media_type: OptStr = Field(default=None, description="Media type (Optional)")
    headers: SeqOfDoubleStrs | None = Field(
        default=None, description="Response's headers", min_length=1
    )


class ResponseContextMixin[T: ResponseContext | None = ResponseContext | None](
    BaseModel
):
    response_context: T = Field(description="Response's context")


class Response[
    S: bool = bool,
    C: StrOrStrEnum = StrOrStrEnum,
    D: Any = Any,
    P: AnyPagination | None = AnyPagination | None,
    M: BaseModel | None = BaseModel | None,
](
    Payload[D, P, M],
    Descriptor[C],
    Success[S],
    BaseModel,
):
    pass


# Error Response
class ErrorResponse(
    NoDataPayload[None],
    ErrorDescriptor,
    Response[Literal[False], ErrorCode, None, None, None],
):
    success: Literal[False] = False
    data: None = None
    pagination: None = None
    metadata: None = None
    other: Any = "Please try again later or contact administrator"


class BadRequestResponse(BadRequestErrorDescriptor, ErrorResponse):
    pass


class UnauthorizedResponse(UnauthorizedErrorDescriptor, ErrorResponse):
    pass


class ForbiddenResponse(ForbiddenErrorDescriptor, ErrorResponse):
    pass


class NotFoundResponse(NotFoundErrorDescriptor, ErrorResponse):
    pass


class MethodNotAllowedResponse(MethodNotAllowedErrorDescriptor, ErrorResponse):
    pass


class ConflictResponse(ConflictErrorDescriptor, ErrorResponse):
    pass


class UnprocessableEntityResponse(UnprocessableEntityErrorDescriptor, ErrorResponse):
    pass


class TooManyRequestsResponse(TooManyRequestsErrorDescriptor, ErrorResponse):
    pass


class InternalServerErrorResponse(InternalServerErrorDescriptor, ErrorResponse):
    pass


class NotImplementedResponse(NotImplementedErrorDescriptor, ErrorResponse):
    pass


class BadGatewayResponse(BadGatewayErrorDescriptor, ErrorResponse):
    pass


class ServiceUnavailableResponse(ServiceUnavailableErrorDescriptor, ErrorResponse):
    pass


AnyErrorResponseType = (
    type[BadRequestResponse]
    | type[UnauthorizedResponse]
    | type[ForbiddenResponse]
    | type[NotFoundResponse]
    | type[MethodNotAllowedResponse]
    | type[ConflictResponse]
    | type[UnprocessableEntityResponse]
    | type[TooManyRequestsResponse]
    | type[InternalServerErrorResponse]
    | type[NotImplementedResponse]
    | type[BadGatewayResponse]
    | type[ServiceUnavailableResponse]
)
AnyErrorResponse = (
    BadRequestResponse
    | UnauthorizedResponse
    | ForbiddenResponse
    | NotFoundResponse
    | MethodNotAllowedResponse
    | ConflictResponse
    | UnprocessableEntityResponse
    | TooManyRequestsResponse
    | InternalServerErrorResponse
    | NotImplementedResponse
    | BadGatewayResponse
    | ServiceUnavailableResponse
)


class ErrorResponseFactory:
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.BAD_REQUEST, 400],
        /,
    ) -> type[BadRequestResponse]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.UNAUTHORIZED, 401],
        /,
    ) -> type[UnauthorizedResponse]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.FORBIDDEN, 403],
        /,
    ) -> type[ForbiddenResponse]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.NOT_FOUND, 404],
        /,
    ) -> type[NotFoundResponse]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.METHOD_NOT_ALLOWED, 405],
        /,
    ) -> type[MethodNotAllowedResponse]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.CONFLICT, 409],
        /,
    ) -> type[ConflictResponse]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.UNPROCESSABLE_ENTITY, 422],
        /,
    ) -> type[UnprocessableEntityResponse]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.TOO_MANY_REQUESTS, 429],
        /,
    ) -> type[TooManyRequestsResponse]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.INTERNAL_SERVER_ERROR, 500],
        /,
    ) -> type[InternalServerErrorResponse]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.NOT_IMPLEMENTED, 501],
        /,
    ) -> type[NotImplementedResponse]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.BAD_GATEWAY, 502],
        /,
    ) -> type[BadGatewayResponse]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: Literal[ErrorCode.SERVICE_UNAVAILABLE, 503],
        /,
    ) -> type[ServiceUnavailableResponse]: ...
    @overload
    @staticmethod
    def cls_from_code(
        code: ErrorCode | int,
        /,
    ) -> AnyErrorResponseType: ...
    @staticmethod
    def cls_from_code(
        code: ErrorCode | int,
        /,
    ) -> AnyErrorResponseType:
        if code is ErrorCode.BAD_REQUEST or code == 400:
            return BadRequestResponse
        elif code is ErrorCode.UNAUTHORIZED or code == 401:
            return UnauthorizedResponse
        elif code is ErrorCode.FORBIDDEN or code == 403:
            return ForbiddenResponse
        elif code is ErrorCode.NOT_FOUND or code == 404:
            return NotFoundResponse
        elif code is ErrorCode.METHOD_NOT_ALLOWED or code == 405:
            return MethodNotAllowedResponse
        elif code is ErrorCode.CONFLICT or code == 409:
            return ConflictResponse
        elif code is ErrorCode.UNPROCESSABLE_ENTITY or code == 422:
            return UnprocessableEntityResponse
        elif code is ErrorCode.TOO_MANY_REQUESTS or code == 429:
            return TooManyRequestsResponse
        elif code is ErrorCode.INTERNAL_SERVER_ERROR or code == 500:
            return InternalServerErrorResponse
        elif code is ErrorCode.NOT_IMPLEMENTED or code == 501:
            return NotImplementedResponse
        elif code is ErrorCode.BAD_GATEWAY or code == 502:
            return BadGatewayResponse
        elif code is ErrorCode.SERVICE_UNAVAILABLE or code == 503:
            return ServiceUnavailableResponse
        raise ValueError(f"Unable to determine error response class for code: {code}")

    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.BAD_REQUEST, 400],
        *,
        message: OptStr = None,
        description: OptStr = None,
        other: Any = None,
    ) -> BadRequestResponse: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.UNAUTHORIZED, 401],
        *,
        message: OptStr = None,
        description: OptStr = None,
        other: Any = None,
    ) -> UnauthorizedResponse: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.FORBIDDEN, 403],
        *,
        message: OptStr = None,
        description: OptStr = None,
        other: Any = None,
    ) -> ForbiddenResponse: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.NOT_FOUND, 404],
        *,
        message: OptStr = None,
        description: OptStr = None,
        other: Any = None,
    ) -> NotFoundResponse: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.METHOD_NOT_ALLOWED, 405],
        *,
        message: OptStr = None,
        description: OptStr = None,
        other: Any = None,
    ) -> MethodNotAllowedResponse: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.CONFLICT, 409],
        *,
        message: OptStr = None,
        description: OptStr = None,
        other: Any = None,
    ) -> ConflictResponse: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.UNPROCESSABLE_ENTITY, 422],
        *,
        message: OptStr = None,
        description: OptStr = None,
        other: Any = None,
    ) -> UnprocessableEntityResponse: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.TOO_MANY_REQUESTS, 429],
        *,
        message: OptStr = None,
        description: OptStr = None,
        other: Any = None,
    ) -> TooManyRequestsResponse: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.INTERNAL_SERVER_ERROR, 500],
        *,
        message: OptStr = None,
        description: OptStr = None,
        other: Any = None,
    ) -> InternalServerErrorResponse: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.NOT_IMPLEMENTED, 501],
        *,
        message: OptStr = None,
        description: OptStr = None,
        other: Any = None,
    ) -> NotImplementedResponse: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.BAD_GATEWAY, 502],
        *,
        message: OptStr = None,
        description: OptStr = None,
        other: Any = None,
    ) -> BadGatewayResponse: ...
    @overload
    @staticmethod
    def from_code(
        code: Literal[ErrorCode.SERVICE_UNAVAILABLE, 503],
        *,
        message: OptStr = None,
        description: OptStr = None,
        other: Any = None,
    ) -> ServiceUnavailableResponse: ...
    @overload
    @staticmethod
    def from_code(
        code: ErrorCode | int,
        *,
        message: OptStr = None,
        description: OptStr = None,
        other: Any = None,
    ) -> AnyErrorResponse: ...
    @staticmethod
    def from_code(
        code: ErrorCode | int,
        *,
        message: OptStr = None,
        description: OptStr = None,
        other: Any = None,
    ) -> AnyErrorResponse:
        obj = {}
        if message is not None:
            obj["message"] = message
        if description is not None:
            obj["description"] = description
        if other is not None:
            obj["other"] = other
        return ErrorResponseFactory.cls_from_code(code).model_validate(obj)


OTHER_RESPONSES: dict[
    IntOrStr,
    StrToAnyDict,
] = {
    400: {
        "description": "Bad Request Response",
        "model": BadRequestResponse,
    },
    401: {
        "description": "Unauthorized Response",
        "model": UnauthorizedResponse,
    },
    403: {
        "description": "Forbidden Response",
        "model": ForbiddenResponse,
    },
    404: {
        "description": "Not Found Response",
        "model": NotFoundResponse,
    },
    405: {
        "description": "Method Not Allowed Response",
        "model": MethodNotAllowedResponse,
    },
    409: {
        "description": "Conflict Response",
        "model": ConflictResponse,
    },
    422: {
        "description": "Unprocessable Entity Response",
        "model": UnprocessableEntityResponse,
    },
    429: {
        "description": "Too Many Requests Response",
        "model": TooManyRequestsResponse,
    },
    500: {
        "description": "Internal Server Error Response",
        "model": InternalServerErrorResponse,
    },
    501: {
        "description": "Not Implemented Response",
        "model": NotImplementedResponse,
    },
    502: {
        "description": "Bad Gateway Response",
        "model": BadGatewayResponse,
    },
    503: {
        "description": "Service Unavailable Response",
        "model": ServiceUnavailableResponse,
    },
}


class SuccessResponse[
    D: Any = Any,
    P: AnyPagination | None = AnyPagination | None,
    M: BaseModel | None = BaseModel | None,
](
    SuccessDescriptor,
    Response[Literal[True], SuccessCode, D, P, M],
):
    success: Literal[True] = True


class AnyDataResponse[
    D: Any = Any,
    P: AnyPagination | None = AnyPagination | None,
    M: BaseModel | None = BaseModel | None,
](
    AnyDataSuccessDescriptor,
    SuccessResponse[D, P, M],
):
    pass


class NoDataResponse[M: BaseModel | None = BaseModel | None](
    NoDataPayload[M],
    NoDataSuccessDescriptor,
    SuccessResponse[None, None, M],
):
    data: None = None
    pagination: None = None

    @classmethod
    def new(
        cls,
        *,
        message: OptStr = None,
        description: OptStr = None,
        metadata: M = None,
        other: Any = None,
    ) -> NoDataResponse[M]:
        descriptor = NoDataSuccessDescriptor()
        return cls(
            message=message if message is not None else descriptor.message,
            description=(
                description if description is not None else descriptor.description
            ),
            metadata=metadata,
            other=other,
        )


class SingleDataResponse[D: Any = Any, M: BaseModel | None = BaseModel | None](
    SingleDataPayload[D, M],
    SingleDataSuccessDescriptor,
    SuccessResponse[D, None, M],
):
    pagination: None = None

    @classmethod
    def new(
        cls,
        *,
        message: OptStr = None,
        description: OptStr = None,
        data: D,
        metadata: M = None,
        other: Any = None,
    ) -> SingleDataResponse[D, M]:
        descriptor = SingleDataSuccessDescriptor()
        return cls(
            message=message if message is not None else descriptor.message,
            description=(
                description if description is not None else descriptor.description
            ),
            data=data,
            metadata=metadata,
            other=other,
        )


class HealthResponse(SingleDataResponse[HealthData, None]):
    data: HealthData = Field(
        default_factory=HealthData, description="Health response's data"
    )
    metadata: None = Field(default=None, description="Health response's metadata")


class PingResponse(SingleDataResponse[PingData, None]):
    data: PingData = Field(default_factory=PingData, description="Ping response's data")
    metadata: None = Field(default=None, description="Ping response's metadata")


class CheckDataResponse[M: BaseModel | None = BaseModel | None](
    SingleDataResponse[CheckData, M]
):
    pass


class CountDataResponse[M: BaseModel | None = BaseModel | None](
    SingleDataResponse[CountData, M]
):
    pass


class SingleDataPairResponse[D: Any = Any, M: BaseModel | None = BaseModel | None](
    SingleDataPairPayload[D, M],
    SingleDataPairSuccessDescriptor,
    SuccessResponse[DataPair[D, D], None, M],
):
    pagination: None = None

    @classmethod
    def new(
        cls,
        *,
        message: OptStr = None,
        description: OptStr = None,
        old_data: D,
        new_data: D,
        metadata: M = None,
        other: Any = None,
    ) -> SingleDataPairResponse[D, M]:
        descriptor = SingleDataPairSuccessDescriptor()
        return cls(
            message=message if message is not None else descriptor.message,
            description=(
                description if description is not None else descriptor.description
            ),
            data=DataPair[D, D](
                old=old_data,
                new=new_data,
            ),
            metadata=metadata,
            other=other,
        )


class MultipleDataResponse[
    D: Any = Any,
    P: AnyPagination = AnyPagination,
    M: BaseModel | None = BaseModel | None,
](
    MultipleDataPayload[D, P, M],
    MultipleDataSuccessDescriptor,
    SuccessResponse[Seq[D], P, M],
):
    @classmethod
    def new(
        cls,
        *,
        message: OptStr = None,
        description: OptStr = None,
        data: Seq[D],
        pagination: P,
        metadata: M = None,
        other: Any = None,
    ) -> MultipleDataResponse[D, P, M]:
        descriptor = MultipleDataSuccessDescriptor()
        return cls(
            message=message if message is not None else descriptor.message,
            description=(
                description if description is not None else descriptor.description
            ),
            data=data,
            pagination=pagination,
            metadata=metadata,
            other=other,
        )


class MultipleDataPairResponse[
    D: Any = Any,
    P: AnyPagination = AnyPagination,
    M: BaseModel | None = BaseModel | None,
](
    MultipleDataPairPayload[D, P, M],
    MultipleDataPairSuccessDescriptor,
    SuccessResponse[DataPair[Seq[D], Seq[D]], P, M],
):
    @classmethod
    def new(
        cls,
        *,
        message: OptStr = None,
        description: OptStr = None,
        old_data: Seq[D],
        new_data: Seq[D],
        pagination: P,
        metadata: M = None,
        other: Any = None,
    ) -> MultipleDataPairResponse[D, P, M]:
        descriptor = MultipleDataPairSuccessDescriptor()
        return cls(
            message=message if message is not None else descriptor.message,
            description=(
                description if description is not None else descriptor.description
            ),
            data=DataPair[Seq[D], Seq[D]](
                old=old_data,
                new=new_data,
            ),
            pagination=pagination,
            metadata=metadata,
            other=other,
        )


AnySuccessResponse = (
    AnyDataResponse
    | NoDataResponse
    | SingleDataResponse
    | SingleDataPairResponse
    | MultipleDataResponse
    | MultipleDataPairResponse
)


AnyResponse = AnyErrorResponse | AnySuccessResponse


class ResponseMixin[T: AnyResponse | None = AnyResponse | None](BaseModel):
    response: T = Field(description="Response")
