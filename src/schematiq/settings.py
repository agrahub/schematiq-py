import socket
from functools import cached_property
from typing import ClassVar, Literal
from uuid import UUID

from pydantic import BaseModel, Field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict
from typal.dicts import StrToAnyDict
from typal.unions import IntOrStr


class ClientSettings(BaseSettings):
    model_config: ClassVar[SettingsConfigDict] = SettingsConfigDict(extra="ignore")

    CLIENT_ID: UUID = Field(description="Client's ID")
    CLIENT_SECRET: UUID = Field(description="Client's Secret")


class GoogleSettings(BaseSettings):
    model_config: ClassVar[SettingsConfigDict] = SettingsConfigDict(extra="ignore")

    GOOGLE_APPLICATION_CREDENTIALS: str = Field(
        description="Google Cloud Credentials file path"
    )

    GOOGLE_CLOUD_PROJECT: str = Field(description="Google Cloud Project ID")


class ApplicationContext(BaseSettings):
    model_config: ClassVar[SettingsConfigDict] = SettingsConfigDict(extra="ignore")

    instance_id: str = Field(
        default_factory=socket.gethostname,
        validation_alias="INSTANCE_ID",
    )
    application: str = Field(default="application", validation_alias="APPLICATION")
    environment: str = Field(default="development", validation_alias="ENVIRONMENT")
    service_key: str = Field(default="service", validation_alias="SERVICE_KEY")


class ApplicationContextMixin(BaseModel):
    application_context: ApplicationContext = Field(
        default_factory=ApplicationContext,
        description="Application's context",
    )


class ApplicationSettings(BaseSettings):
    model_config: ClassVar[SettingsConfigDict] = SettingsConfigDict(extra="ignore")

    # Instance related settings
    INSTANCE_ID: str = Field(
        default_factory=socket.gethostname, description="Instance's ID"
    )

    # Application related settings
    APPLICATION: str = Field(default="application", description="Application's name")

    # Service related settings
    ENVIRONMENT: str = Field(default="development", description="Environment")
    SERVICE_KEY: str = Field(default="service", description="Service's key")
    SERVICE_NAME: str = Field(default="Service", description="Service's name")

    @cached_property
    def context(self) -> ApplicationContext:
        return ApplicationContext(
            instance_id=self.INSTANCE_ID,
            application=self.APPLICATION,
            environment=self.ENVIRONMENT,
            service_key=self.SERVICE_KEY,
        )


class ServingSettings(BaseSettings):
    model_config: ClassVar[SettingsConfigDict] = SettingsConfigDict(extra="ignore")

    EXECUTION: Literal["container", "direct"] = Field(
        default="container", description="Execution mode"
    )
    RELOAD: bool = Field(description="Reload")

    @model_validator(mode="before")
    def define_default_reload(cls, data: StrToAnyDict):
        if "RELOAD" not in data:
            environment = data["ENVIRONMENT"]
            execution = data["EXECUTION"]
            data["RELOAD"] = environment == "development" and execution == "direct"
        return data

    HOST: str = Field(default="127.0.0.1", description="Application's host")
    APPLICATION_PORT: int = Field(default=8000, description="Application's port")
    HOST_PORT: int = Field(default=8000, description="Host's port")

    @cached_property
    def port(self) -> int:
        if self.EXECUTION == "direct" and self.ENVIRONMENT == "development":
            return self.HOST_PORT
        else:
            return self.APPLICATION_PORT

    ROOT_PATH: str = Field(default="", description="Application's root path")

    DOCKER_NETWORK: str = Field(description="Docker's network")

    CONTAINER_MEMORY: IntOrStr | None = Field(
        default=None,
        description="Container's memory",
        examples=["512m", "2g", 1073741824],
    )
