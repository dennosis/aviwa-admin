from ..core.config import auth_settings
from ..core.soe.repositories.soe_user_repository import SoeUserRepository
from ..core.soe.repositories.soe_organizations_repository import (
    SoeOrganizationRepository,
)


def get_soe_user_repository() -> SoeUserRepository:
    return SoeUserRepository(
        auth_settings.SOE_API_URL, auth_settings.SOE_API_SYSTEM_ACRONYM
    )


def get_soe_organization_repository() -> SoeOrganizationRepository:
    return SoeOrganizationRepository(
        auth_settings.SOE_API_URL,
    )
