from datetime import date
from enum import StrEnum
from typing import Any, Self

from pydantic import BaseModel, Field, computed_field
from typal.dates import OptDate, SeqOfDates
from typal.integers import OptInt, SeqOfInts
from typal.strings import OptStr, SeqOfStrs
from typal.unions import (
    IntOrUUID,
    SeqOfIntsOrUUIDs,
)
from typal.uuids import OptUUID, SeqOfUUIDs


class IdentifierType[T: StrEnum = StrEnum](BaseModel):
    type: T = Field(description="Identifier's type")


class IdentifierValue[V: Any = Any](BaseModel):
    value: V = Field(description="Identifier's value")


class Identifier[T: StrEnum = StrEnum, V: Any = Any](
    IdentifierValue[V], IdentifierType[T]
):
    pass


class IdentifierMixin[I: Identifier = Identifier](BaseModel):
    identifier: I = Field(description="Identifier")


# Id
class Id[T: IntOrUUID | None = IntOrUUID | None](BaseModel):
    id: T = Field(description="Id")


class IntId[T: OptInt = OptInt](BaseModel):
    id: T = Field(description="Id (Integer)", ge=1)


class UUIDId[T: OptUUID = OptUUID](BaseModel):
    id: T = Field(description="Id (UUID)")


# Ids
class Ids[T: SeqOfIntsOrUUIDs | None = SeqOfIntsOrUUIDs | None](BaseModel):
    ids: T = Field(description="Ids", min_length=1)


class IntIds[T: SeqOfInts | None = SeqOfInts | None](BaseModel):
    ids: T = Field(description="Ids (Integers)", min_length=1)


class UUIDIds[T: SeqOfUUIDs | None = SeqOfUUIDs | None](BaseModel):
    ids: T = Field(description="Ids (UUIDs)", min_length=1)


# UUID
class UUID[T: OptUUID = OptUUID](BaseModel):
    uuid: T = Field(description="UUID")


class UUIDs[T: SeqOfUUIDs | None = SeqOfUUIDs | None](BaseModel):
    uuids: T = Field(description="UUIDs", min_length=1)


# Identifier
class IdCard[T: OptStr = OptStr](BaseModel):
    id_card: T = Field(description="ID Card")


class IdCards[T: SeqOfStrs | None = SeqOfStrs | None](BaseModel):
    id_cards: T = Field(description="ID Cards", min_length=1)


class Passport[T: OptStr = OptStr](BaseModel):
    passport: T = Field(description="Passport")


class Passports[T: SeqOfStrs | None = SeqOfStrs | None](BaseModel):
    passports: T = Field(description="Passports", min_length=1)


class Key[T: OptStr = OptStr](BaseModel):
    key: T = Field(description="Key")


class Keys[T: SeqOfStrs | None = SeqOfStrs | None](BaseModel):
    keys: T = Field(description="Keys", min_length=1)


class FullName[T: OptStr = OptStr](BaseModel):
    full_name: T = Field(description="Full Name")


class FullNames[T: SeqOfStrs | None = SeqOfStrs | None](BaseModel):
    full_names: T = Field(description="Full Names", min_length=1)


class Name[T: OptStr = OptStr](BaseModel):
    name: T = Field(description="Name")


class Names[T: SeqOfStrs | None = SeqOfStrs | None](BaseModel):
    names: T = Field(description="Names", min_length=1)


class Age(BaseModel):
    raw: float = Field(default=0.0, description="Age", ge=0.0)
    year: int = Field(default=0, description="Year", ge=0)
    month: int = Field(default=0, description="Month", ge=0)
    day: int = Field(default=0, description="Day", ge=0)

    @classmethod
    def from_date_of_birth(cls, date_of_birth: OptDate) -> Self:
        if date_of_birth is None:
            return cls()

        today = date.today()

        # Compute Y/M/D difference
        y = today.year - date_of_birth.year
        m = today.month - date_of_birth.month
        d = today.day - date_of_birth.day

        # Normalize negative days/months
        if d < 0:
            m -= 1
            # Approx: last month's number of days
            # If precision needed you can use calendar.monthrange
            prev_month = (today.month - 1) or 12
            prev_year = today.year if today.month > 1 else today.year - 1
            from calendar import monthrange

            d += monthrange(prev_year, prev_month)[1]

        if m < 0:
            y -= 1
            m += 12

        raw = y + m / 12 + d / 365.25

        return cls(raw=raw, year=y, month=m, day=d)


class AgeMixin(BaseModel):
    age: Age = Field(default_factory=Age, description="Age")


class DateOfBirth[T: OptDate = OptDate](BaseModel):
    date_of_birth: T = Field(description="Date of Birth")

    @computed_field
    @property
    def age(self) -> Age:
        return Age.from_date_of_birth(self.date_of_birth)


class DateOfBirths[T: SeqOfDates | None = SeqOfDates | None](BaseModel):
    date_of_births: T = Field(description="Date of Births")


class PlaceOfBirth[T: OptStr = OptStr](BaseModel):
    place_of_birth: T = Field(description="Place of Birth")


class PlaceOfBirths[T: SeqOfStrs | None = SeqOfStrs | None](BaseModel):
    place_of_births: T = Field(description="Place of Births")


# ----- ----- ----- Client ID ----- ----- ----- #


class ClientId[T: IntOrUUID | None = IntOrUUID | None](BaseModel):
    client_id: T = Field(description="Client's ID")


class IntClientId[T: OptInt = OptInt](BaseModel):
    client_id: T = Field(description="Client's ID", ge=1)


class UUIDClientId[T: OptUUID = OptUUID](BaseModel):
    client_id: T = Field(description="Client's ID")


class ClientIds[T: SeqOfIntsOrUUIDs | None = SeqOfIntsOrUUIDs | None](BaseModel):
    client_ids: T = Field(description="Client's IDs")


class IntClientIds[T: SeqOfInts | None = SeqOfInts | None](BaseModel):
    client_ids: T = Field(description="Client's IDs")


class UUIDClientIds[T: SeqOfUUIDs | None = SeqOfUUIDs | None](BaseModel):
    client_ids: T = Field(description="Client's IDs")


# ----- ----- ----- Organization ID ----- ----- ----- #


class OrganizationId[T: IntOrUUID | None = IntOrUUID | None](BaseModel):
    organization_id: T = Field(description="Organization's ID")


class IntOrganizationId[T: OptInt = OptInt](BaseModel):
    organization_id: T = Field(description="Organization's ID", ge=1)


class UUIDOrganizationId[T: OptUUID = OptUUID](BaseModel):
    organization_id: T = Field(description="Organization's ID")


class OrganizationIds[T: SeqOfIntsOrUUIDs | None = SeqOfIntsOrUUIDs | None](BaseModel):
    organization_ids: T = Field(description="Organization's IDs")


class IntOrganizationIds[T: SeqOfInts | None = SeqOfInts | None](BaseModel):
    organization_ids: T = Field(description="Organization's IDs")


class UUIDOrganizationIds[T: SeqOfUUIDs | None = SeqOfUUIDs | None](BaseModel):
    organization_ids: T = Field(description="Organization's IDs")


# ----- ----- ----- Parent ID ----- ----- ----- #


class ParentId[T: IntOrUUID | None = IntOrUUID | None](BaseModel):
    parent_id: T = Field(description="Parent's ID")


class IntParentId[T: OptInt = OptInt](BaseModel):
    parent_id: T = Field(description="Parent's ID", ge=1)


class UUIDParentId[T: OptUUID = OptUUID](BaseModel):
    parent_id: T = Field(description="Parent's ID")


class ParentIds[T: SeqOfIntsOrUUIDs | None = SeqOfIntsOrUUIDs | None](BaseModel):
    parent_ids: T = Field(description="Parent's IDs")


class IntParentIds[T: SeqOfInts | None = SeqOfInts | None](BaseModel):
    parent_ids: T = Field(description="Parent's IDs")


class UUIDParentIds[T: SeqOfUUIDs | None = SeqOfUUIDs | None](BaseModel):
    parent_ids: T = Field(description="Parent's IDs")


# ----- ----- ----- Principal ID ----- ----- ----- #


class PrincipalId[T: IntOrUUID | None = IntOrUUID | None](BaseModel):
    principal_id: T = Field(description="Principal's ID")


class IntPrincipalId[T: OptInt = OptInt](BaseModel):
    principal_id: T = Field(description="Principal's ID", ge=1)


class UUIDPrincipalId[T: OptUUID = OptUUID](BaseModel):
    principal_id: T = Field(description="Principal's ID")


class PrincipalIds[T: SeqOfIntsOrUUIDs | None = SeqOfIntsOrUUIDs | None](BaseModel):
    principal_ids: T = Field(description="Principal's IDs")


class IntPrincipalIds[T: SeqOfInts | None = SeqOfInts | None](BaseModel):
    principal_ids: T = Field(description="Principal's IDs")


class UUIDPrincipalIds[T: SeqOfUUIDs | None = SeqOfUUIDs | None](BaseModel):
    principal_ids: T = Field(description="Principal's IDs")


# ----- ----- ----- Source ID ----- ----- ----- #


class SourceId[T: IntOrUUID | None = IntOrUUID | None](BaseModel):
    source_id: T = Field(description="Source's ID")


class IntSourceId[T: OptInt = OptInt](BaseModel):
    source_id: T = Field(description="Source's ID", ge=1)


class UUIDSourceId[T: OptUUID = OptUUID](BaseModel):
    source_id: T = Field(description="Source's ID")


class SourceIds[T: SeqOfIntsOrUUIDs | None = SeqOfIntsOrUUIDs | None](BaseModel):
    source_ids: T = Field(description="Source's IDs")


class IntSourceIds[T: SeqOfInts | None = SeqOfInts | None](BaseModel):
    source_ids: T = Field(description="Source's IDs")


class UUIDSourceIds[T: SeqOfUUIDs | None = SeqOfUUIDs | None](BaseModel):
    source_ids: T = Field(description="Source's IDs")


# ----- ----- ----- Target ID ----- ----- ----- #


class TargetId[T: IntOrUUID | None = IntOrUUID | None](BaseModel):
    target_id: T = Field(description="Target's ID")


class IntTargetId[T: OptInt = OptInt](BaseModel):
    target_id: T = Field(description="Target's ID", ge=1)


class UUIDTargetId[T: OptUUID = OptUUID](BaseModel):
    target_id: T = Field(description="Target's ID")


class TargetIds[T: SeqOfIntsOrUUIDs | None = SeqOfIntsOrUUIDs | None](BaseModel):
    target_ids: T = Field(description="Target's IDs")


class IntTargetIds[T: SeqOfInts | None = SeqOfInts | None](BaseModel):
    target_ids: T = Field(description="Target's IDs")


class UUIDTargetIds[T: SeqOfUUIDs | None = SeqOfUUIDs | None](BaseModel):
    target_ids: T = Field(description="Target's IDs")


# ----- ----- ----- User ID ----- ----- ----- #


class UserId[T: IntOrUUID | None = IntOrUUID | None](BaseModel):
    user_id: T = Field(description="User's ID")


class IntUserId[T: OptInt = OptInt](BaseModel):
    user_id: T = Field(description="User's ID", ge=1)


class UUIDUserId[T: OptUUID = OptUUID](BaseModel):
    user_id: T = Field(description="User's ID")


class UserIds[T: SeqOfIntsOrUUIDs | None = SeqOfIntsOrUUIDs | None](BaseModel):
    user_ids: T = Field(description="User's IDs")


class IntUserIds[T: SeqOfInts | None = SeqOfInts | None](BaseModel):
    user_ids: T = Field(description="User's IDs")


class UUIDUserIds[T: SeqOfUUIDs | None = SeqOfUUIDs | None](BaseModel):
    user_ids: T = Field(description="User's IDs")
