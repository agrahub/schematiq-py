from pydantic import BaseModel, Field
from typal.integers import ManyInts
from typal.strings import OptStr
from user_agents.parsers import parse  # pyright: ignore[reportUnknownVariableType]


class Browser(BaseModel):
    family: str = Field(description="Browser's family")
    version: ManyInts = Field(description="Browser's version")
    version_string: str = Field(description="Browser's version string")


class OperatingSystem(BaseModel):
    family: str = Field(description="OS's family")
    version: ManyInts = Field(description="OS's version")
    version_string: str = Field(description="OS's version string")


class Device(BaseModel):
    family: str = Field(description="Device's family")
    brand: OptStr = Field(default=None, description="Device's brand")
    model: OptStr = Field(default=None, description="Device's model")


class UserAgent(BaseModel):
    ua_string: str = Field(description="Raw User-Agent header")
    browser: Browser = Field(description="Browser User-Agent")
    os: OperatingSystem = Field(description="OS User-Agent")
    device: Device = Field(description="Platform User-Agent")

    is_mobile: bool = Field(description="Whether is mobile")
    is_tablet: bool = Field(description="Whether is tablet")
    is_pc: bool = Field(description="Whether is PC")
    is_bot: bool = Field(description="Whether is bot")
    is_touch_capable: bool = Field(description="Whether is touch capable")
    is_email_client: bool = Field(description="Whether is email client")

    @classmethod
    def from_string(cls, user_agent_string: str) -> UserAgent:
        parsed_user_agent = parse(user_agent_string)
        return cls.model_validate(parsed_user_agent, from_attributes=True)
