from typing import Generic, List, Optional, Type
from services.base_read_service import BaseReadService
from core.types import ModelT, ResponseSchemaT
from commons.utils.schema import to_response_list, to_response


class BaseReadController(Generic[ModelT, ResponseSchemaT]):
    response_schema: Type[ResponseSchemaT] = None

    def __init__(
        self,
        service: Type[BaseReadService[ModelT]],
        *,
        response_schema: Optional[Type[ResponseSchemaT]] = None,
    ):
        self.service = service
        self.response_schema = response_schema or getattr(
            self.__class__, "response_schema", None
        )
        if self.response_schema is None:
            raise TypeError(
                f"❌ A classe '{self.__class__.__name__}' deve definir os atributo 'response_schema' "
                f"(por herança ou via __init__)."
            )

    def list(self) -> List[ResponseSchemaT]:
        return to_response_list(self.response_schema, self.service.list())

    def get(self, item_id: int) -> Optional[ResponseSchemaT]:
        return to_response(self.response_schema, self.service.get(item_id))
