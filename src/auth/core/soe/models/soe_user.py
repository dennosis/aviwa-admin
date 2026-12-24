from typing import List
from pydantic import BaseModel, Field, ConfigDict
from .soe_user_action import SoeUserAction


class SoeUser(BaseModel):
    user_code: int = Field(..., alias="codUsuario")
    organization_acronym: str = Field(..., alias="organizacao")
    enrollment: int = Field(..., alias="matricula")
    actions: List[SoeUserAction] = Field(default_factory=list, alias="acoes")

    model_config = ConfigDict(
        validate_by_name=True,
        populate_by_name=True,
    )
