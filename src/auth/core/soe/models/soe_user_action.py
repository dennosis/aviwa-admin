from pydantic import BaseModel, Field, ConfigDict


class SoeUserAction(BaseModel):
    system_acronym: str = Field(..., alias="siglaSistema")
    object_name: str = Field(..., alias="nomeObjeto")
    object_external_name: str = Field(..., alias="nomeExtObjeto")
    name: str = Field(..., alias="nomeAcao")
    external_name: str = Field(..., alias="nomeExtAcao")
    blocked: bool = Field(..., alias="indBloq")
    audited: bool = Field(..., alias="indAud")

    model_config = ConfigDict(
        validate_by_name=True,
        populate_by_name=True,
    )
