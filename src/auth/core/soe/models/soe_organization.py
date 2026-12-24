from typing import Optional
from pydantic import BaseModel, Field, ConfigDict


class SoeOrganization(BaseModel):
    code: int = Field(..., alias="cod")
    name: str = Field(..., alias="nome")
    acronym: str = Field(..., alias="sigla")
    company_tax_id: Optional[str] = Field(None, alias="cnpj")
    parent_code: Optional[int] = Field(None, alias="codPai")
    parent_acronym: Optional[str] = Field(None, alias="siglaPai")

    model_config = ConfigDict(
        validate_by_name=True,
        populate_by_name=True,
    )
