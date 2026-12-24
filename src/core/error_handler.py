from typing import Any
from fastapi import status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from auth.core.exceptions import UnauthorizedError
from core.constants import ResponseMessages
from core.exceptions import (
    ValidationError,
    ConflictError,
    NotFoundError,
    PermissionDeniedError,
    IntegrityError,
)
from commons.utils.text import to_lower_camel


def response_content(error: Any, status_code: int) -> JSONResponse:
    return JSONResponse(
        status_code=status_code,
        content={"detail": str(error) or ResponseMessages.DEFAULT.get(status_code)},
    )


def simplify_request_validation_error(exc: RequestValidationError) -> str:
    mensagens = []

    for erro in exc.errors():
        # A estrutura típica de 'loc' é algo como ('body', 'campo')
        origem = erro["loc"][0] if len(erro["loc"]) > 0 else "body"
        campo = ".".join(str(l) for l in erro["loc"][1:]) or "(valor)"
        msg = str(erro["msg"]).lower()

        # Texto base de acordo com a origem
        if origem == "body":
            prefixo = f"O campo {{{to_lower_camel(campo)}}}"
        elif origem == "query":
            prefixo = f"O parâmetro de consulta '{campo}'"
        elif origem == "path":
            prefixo = f"O parâmetro de rota '{campo}'"
        elif origem == "header":
            prefixo = f"O cabeçalho '{campo}'"
        elif origem == "cookie":
            prefixo = f"O cookie '{campo}'"
        else:
            prefixo = f"O campo '{campo}'"

        # Tipos comuns de erro
        if msg == "field required":
            final_msg = f"{prefixo} é obrigatório."
        elif "type_error" in erro["type"]:
            final_msg = f"{prefixo} possui valor inválido."
        elif "value_error.missing" in erro["type"]:
            final_msg = f"{prefixo} está ausente."
        elif "none is not an allowed value" in msg:
            final_msg = f"{prefixo} não pode ser nulo."
        else:
            final_msg = f"{prefixo} está incorreto ({msg})."

        mensagens.append(final_msg)

    # Junta todas as mensagens em uma única linha
    return " ".join(mensagens)


# pylint: disable=too-many-return-statements
def handle_exception(e: Exception) -> JSONResponse:

    if isinstance(e, RequestValidationError):
        return response_content(
            simplify_request_validation_error(e), status.HTTP_422_UNPROCESSABLE_CONTENT
        )

    if isinstance(e, ValidationError):
        return response_content(e, status.HTTP_400_BAD_REQUEST)

    if isinstance(e, UnauthorizedError):
        return response_content(e, status.HTTP_401_UNAUTHORIZED)

    if isinstance(e, PermissionDeniedError):
        return response_content(e, status.HTTP_403_FORBIDDEN)

    if isinstance(e, NotFoundError):
        return response_content(e, status.HTTP_404_NOT_FOUND)

    if isinstance(e, ConflictError):
        return response_content(e, status.HTTP_409_CONFLICT)

    if isinstance(e, IntegrityError):
        return response_content(e, status.HTTP_422_UNPROCESSABLE_CONTENT)

    return response_content(e, status.HTTP_500_INTERNAL_SERVER_ERROR)
