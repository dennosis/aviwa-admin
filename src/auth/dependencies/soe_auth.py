from typing import Annotated, Optional
from fastapi import Depends
from .requests import get_access_token, get_request_path
from .soe_services import get_soe_user_service
from .soe_repositories import get_soe_user_repository
from ..core.config import auth_settings
from ..core.constants import AuthSoeConsts, AuthPathConsts
from ..core.exceptions import UnauthorizedError
from ..core.soe.models.soe_user import SoeUser
from ..services.soe_jwt_cache_service import SoeJwtCacheService
from ..services.soe_user_cache_service import SoeUserCacheService

DECODER_CACHE_SERVICE: Optional[SoeJwtCacheService] = None
USER_CACHE_SERVICE: Optional[SoeUserCacheService] = None


def init_soe_cache():
    global DECODER_CACHE_SERVICE, USER_CACHE_SERVICE
    DECODER_CACHE_SERVICE = SoeJwtCacheService(issuer_url=auth_settings.SOE_AUTH_URL)
    USER_CACHE_SERVICE = SoeUserCacheService(
        service=get_soe_user_service(repo=get_soe_user_repository()),
        ttl_seconds=1800,
        maxsize=512,
    )


async def verify_soe_auth(
    path: str = Depends(get_request_path),
    access_token: str = Depends(get_access_token),
) -> dict:

    if path in AuthPathConsts.WHITE_LIST:
        return {}

    try:
        claims = DECODER_CACHE_SERVICE.get().decode(access_token)
        return claims
    except Exception as ex:
        raise UnauthorizedError() from ex


async def get_current_soe_user(
    claims: dict = Depends(verify_soe_auth),
    access_token: str = Depends(get_access_token),
) -> SoeUser:
    try:
        return USER_CACHE_SERVICE.get_user(
            user_code=int(claims.get("sub")),
            organization_acronym=claims.get(AuthSoeConsts.SOE_CLAIM_ORGANIZATION),
            enrollment=int(claims.get(AuthSoeConsts.SOE_CLAIM_ENROLLMENT)),
            access_token=access_token,
        )
    except Exception as ex:
        raise UnauthorizedError() from ex


CurrentSoeUser = Annotated[SoeUser, Depends(get_current_soe_user)]
