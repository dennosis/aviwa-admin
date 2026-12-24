from typing import TypeVar, Optional
from pydantic import BaseModel, ConfigDict, model_validator
from models.base_model import Base as BaseDBModel
from commons.utils.text import camel_to_snake, to_lower_camel
from commons.consts.pydantic_configs import BASE_CONFIG


class SnakeInputModel(BaseModel):
    """
    BaseModel que aceita camelCase no input
    e converte automaticamente para snake_case internamente.
    """

    model_config = BASE_CONFIG

    @model_validator(mode="before")
    @classmethod
    def convert_camel_to_snake(cls, values):
        if isinstance(values, dict):
            return {camel_to_snake(k): v for k, v in values.items()}
        return values


class CamelOutputModel(BaseModel):
    """
    BaseModel que converte automaticamente os campos
    para camelCase no response.
    """

    model_config = ConfigDict(
        **BASE_CONFIG,
        alias_generator=to_lower_camel,
    )


class UserAuditSchema(BaseModel):
    created_by: Optional[str] = None
    updated_by: Optional[str] = None


ModelT = TypeVar("ModelT", bound=BaseDBModel)
CreateSchemaT = TypeVar("CreateSchemaT", bound=UserAuditSchema)
UpdateSchemaT = TypeVar("UpdateSchemaT", bound=UserAuditSchema)
ResponseSchemaT = TypeVar("ResponseSchemaT", bound=BaseDBModel)
