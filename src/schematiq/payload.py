from typing import Any

from pydantic import BaseModel, Field
from typal.collections import Seq

from .data import DataMixin, DataPair
from .metadata import MetadataMixin
from .mixins import Other
from .paginations import AnyPagination, PaginationMixin


class Payload[
    D: Any = Any,
    P: AnyPagination | None = AnyPagination | None,
    M: BaseModel | None = BaseModel | None,
](
    Other,
    MetadataMixin[M],
    PaginationMixin[P],
    DataMixin[D],
    BaseModel,
):
    pass


class PayloadMixin[T: Payload = Payload](BaseModel):
    payload: T = Field(description="Payload")


class NoDataPayload[M: BaseModel | None = BaseModel | None](Payload[None, None, M]):
    data: None = None
    pagination: None = None


class SingleDataPayload[D: Any = Any, M: BaseModel | None = BaseModel | None](
    Payload[D, None, M]
):
    pagination: None = None


class SingleDataPairPayload[D: Any = Any, M: BaseModel | None = BaseModel | None](
    Payload[DataPair[D, D], None, M]
):
    pagination: None = None


class MultipleDataPayload[
    D: Any = Any,
    P: AnyPagination = AnyPagination,
    M: BaseModel | None = BaseModel | None,
](Payload[Seq[D], P, M]):
    pass


class MultipleDataPairPayload[
    D: Any = Any,
    P: AnyPagination = AnyPagination,
    M: BaseModel | None = BaseModel | None,
](Payload[DataPair[Seq[D], Seq[D]], P, M]):
    pass
