from datetime import UTC, datetime, timedelta
from typing import ClassVar, Self

from pydantic import BaseModel, Field
from typal.datetimes import OptDatetime
from typal.floats import OptFloat
from typal.strings import SeqOfStrs


class FromTimestamp[T: OptDatetime = OptDatetime](BaseModel):
    from_timestamp: T = Field(description="From timestamp")


class ToTimestamp[T: OptDatetime = OptDatetime](BaseModel):
    to_timestamp: T = Field(description="To timestamp")


class StartTimestamp[T: OptDatetime = OptDatetime](BaseModel):
    started_at: T = Field(description="started_at timestamp")


class FinishTimestamp[T: OptDatetime = OptDatetime](BaseModel):
    finished_at: T = Field(description="finished_at timestamp")


class ExecutionTimestamp[T: OptDatetime = OptDatetime](BaseModel):
    executed_at: T = Field(description="executed_at timestamp")


class CompletionTimestamp[T: OptDatetime = OptDatetime](BaseModel):
    completed_at: T = Field(description="completed_at timestamp")


class CreationTimestamp(BaseModel):
    created_at: datetime = Field(
        default_factory=lambda x: datetime.now(UTC), description="created_at timestamp"
    )


class UpdateTimestamp(BaseModel):
    updated_at: datetime = Field(
        default_factory=lambda x: datetime.now(UTC), description="updated_at timestamp"
    )


class LifecycleTimestamp(UpdateTimestamp, CreationTimestamp):
    pass


class DeletionTimestamp[T: OptDatetime = OptDatetime](BaseModel):
    deleted_at: T = Field(description="deleted_at timestamp")


class RestorationTimestamp[T: OptDatetime = OptDatetime](BaseModel):
    restored_at: T = Field(description="restored_at timestamp")


class DeactivationTimestamp[T: OptDatetime = OptDatetime](BaseModel):
    deactivated_at: T = Field(description="deactivated_at timestamp")


class ActivationTimestamp[T: OptDatetime = OptDatetime](BaseModel):
    activated_at: T = Field(description="activated_at timestamp")


class StatusTimestamp[
    DT: OptDatetime = OptDatetime,
    RT: OptDatetime = OptDatetime,
    ET: OptDatetime = OptDatetime,
    AT: OptDatetime = datetime,
](
    ActivationTimestamp[AT],
    DeactivationTimestamp[ET],
    RestorationTimestamp[RT],
    DeletionTimestamp[DT],
):
    pass


class DataStatusTimestamp(
    StatusTimestamp[
        OptDatetime,
        OptDatetime,
        OptDatetime,
        datetime,
    ],
):
    pass


class DataTimestamp(DataStatusTimestamp, LifecycleTimestamp):
    pass


class Duration[T: OptFloat = OptFloat](BaseModel):
    duration: T = Field(description="Duration")


class Uptime(BaseModel):
    _SECONDS_IN_MINUTE: ClassVar[int] = 60
    _SECONDS_IN_HOUR: ClassVar[int] = 3600
    _SECONDS_IN_DAY: ClassVar[int] = 86400
    _SECONDS_IN_MONTH: ClassVar[int] = 30 * _SECONDS_IN_DAY

    raw: float = Field(default=0.0, description="Raw", ge=0.0)
    month: int = Field(default=0, description="Month", ge=0)
    day: int = Field(default=0, description="Day", ge=0)
    hour: int = Field(default=0, description="Hour", ge=0)
    minute: int = Field(default=0, description="Minute", ge=0)
    second: int = Field(default=0, description="Second", ge=0)

    @classmethod
    def from_raw(cls, raw: float = 0) -> Self:
        sec = int(raw)

        month = sec // cls._SECONDS_IN_MONTH
        sec %= cls._SECONDS_IN_MONTH

        day = sec // cls._SECONDS_IN_DAY
        sec %= cls._SECONDS_IN_DAY

        hour = sec // cls._SECONDS_IN_HOUR
        sec %= cls._SECONDS_IN_HOUR

        minute = sec // cls._SECONDS_IN_MINUTE
        sec %= cls._SECONDS_IN_MINUTE

        second = sec

        return cls(
            raw=raw,
            month=month,
            day=day,
            hour=hour,
            minute=minute,
            second=second,
        )

    @classmethod
    def from_timedelta(cls, timedelta: timedelta) -> Self:
        raw = timedelta.total_seconds()
        return cls.from_raw(raw=raw)

    def stringify(self, long: bool = False, skip_zero: bool = True) -> str:
        """
        Convert uptime into a human-readable string.

        Args:
            long: If True → "3 months 2 days".
                  If False → "3M 2D".
            skip_zero: If True → omit fields with zero value.

        Returns:
            A formatted uptime string.
        """

        parts = [
            ("Month", self.month, "Mo"),
            ("Day", self.day, "D"),
            ("Hour", self.hour, "H"),
            ("Minute", self.minute, "Mi"),
            ("Second", self.second, "S"),
        ]

        output: SeqOfStrs = []

        for name, value, short in parts:
            if skip_zero and value == 0:
                continue

            if long:
                label = name if value == 1 else name + "s"
                output.append(f"{value} {label}")
            else:
                output.append(f"{value}{short}")

        return " ".join(output) if output else "0S"


class UptimeMixin(BaseModel):
    uptime: Uptime = Field(default_factory=Uptime, description="Uptime")
