class DomainError(Exception):
    """Exceção base para regras de negócio."""


class ValidationError(DomainError):
    """Erro genérico de validação de campos de entrada."""


class ConflictError(DomainError):
    """Erro para casos de duplicidade ou conflito de dados."""


class NotFoundError(DomainError):
    """Erro para recursos não encontrados."""


class PermissionDeniedError(DomainError):
    """Erro para falta de permissão ou acesso negado."""


class IntegrityError(DomainError):
    """Erro de integridade referencial (ex: FK inválida)."""
