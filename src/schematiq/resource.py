from typing import Literal, overload

from pydantic import BaseModel, Field
from typal.collections import Seq
from typal.dicts import StrToAnyDict


class ResourceIdentifier(BaseModel):
    key: str = Field(description="Key", pattern=r"^[a-zA-Z0-9_-]+$")
    name: str = Field(description="Name")
    slug: str = Field(description="URL Slug", pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


class Resource(BaseModel):
    identifiers: Seq[ResourceIdentifier] = Field(
        description="Identifiers", min_length=1
    )
    details: StrToAnyDict | None = Field(default=None, description="Details")

    @overload
    def aggregate(self, field: Literal["key"], *, sep: str = "_") -> str: ...
    @overload
    def aggregate(self, field: Literal["name"], *, sep: str = " ") -> str: ...
    @overload
    def aggregate(self, field: Literal["slug"], *, sep: str = "/") -> str: ...
    def aggregate(
        self, field: Literal["key", "name", "slug"] = "key", *, sep: str = "_"
    ) -> str:
        if field == "key":
            return sep.join([id.key for id in self.identifiers])
        elif field == "name":
            return sep.join([id.name for id in self.identifiers])
        elif field == "slug":
            return sep.join([id.slug for id in self.identifiers])


class ResourceMixin[T: Resource | None = Resource | None](BaseModel):
    resource: T = Field(description="Resource")
