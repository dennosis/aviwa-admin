from typing import Generic, Optional, Type
from controllers.base_read_controller import BaseReadController
from services.base_crud_service import BaseCrudService
from core.types import ModelT, CreateSchemaT, UpdateSchemaT, ResponseSchemaT
from commons.utils.schema import to_response


class BaseCrudController(
    BaseReadController[ModelT, ResponseSchemaT],
    Generic[ModelT, CreateSchemaT, UpdateSchemaT, ResponseSchemaT],
):

    service: Type[BaseCrudService[ModelT, CreateSchemaT, UpdateSchemaT]]

    def __init__(
        self,
        service: Type[BaseCrudService[ModelT, CreateSchemaT, UpdateSchemaT]],
        *,
        response_schema: Optional[Type[ResponseSchemaT]] = None,
    ):
        super().__init__(service, response_schema=response_schema)

    def create(self, data: CreateSchemaT) -> ResponseSchemaT:
        return to_response(self.response_schema, self.service.create(data))

    def update(self, item_id: int, data: UpdateSchemaT) -> ResponseSchemaT:
        return to_response(self.response_schema, self.service.update(item_id, data))

    def delete(self, item_id: int):
        return self.service.delete(item_id)
