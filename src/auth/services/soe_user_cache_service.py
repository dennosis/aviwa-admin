from operator import attrgetter
from cachetools import TTLCache, cachedmethod
from ..core.soe.services.soe_user_service import SoeUserService


class SoeUserCacheService:
    """
    Serviço responsável por gerenciar o cache de usuários SOE.
    Evita requisições repetidas ao SOE dentro de um período configurado.
    """

    def __init__(
        self,
        service: SoeUserService,
        ttl_seconds: int = 3600,
        maxsize: int = 512,
    ):
        self.cache = TTLCache(maxsize=maxsize, ttl=ttl_seconds)
        self.service = service

    @cachedmethod(cache=attrgetter("cache"))
    def get_user(
        self,
        user_code: int,
        organization_acronym: str,
        enrollment: int,
        access_token: str,
    ):
        """
        Retorna um usuário SOE, buscando no cache se disponível.
        """
        return self.service.get_soe_user(
            user_code=user_code,
            organization_acronym=organization_acronym,
            enrollment=enrollment,
            access_token=access_token,
        )
