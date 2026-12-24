from typing import TypeVar, List, Optional, Type

ModelT = TypeVar("ModelT")
ResponseSchemaT = TypeVar("ResponseSchemaT")


def to_response(
    schema_cls: Type[ResponseSchemaT],
    obj: Optional[ModelT],
) -> Optional[ResponseSchemaT]:
    if obj is None:
        return None
    if hasattr(schema_cls, "model_validate"):
        return schema_cls.model_validate(obj)
    return schema_cls.from_orm(obj)


def to_response_list(
    schema_cls: Type[ResponseSchemaT],
    objs: List[ModelT],
) -> List[ResponseSchemaT]:
    return [to_response(schema_cls, o) for o in objs]
