from fastapi import Depends
from ..core.soe.repositories.soe_user_repository import SoeUserRepository
from ..core.soe.repositories.soe_organizations_repository import (
    SoeOrganizationRepository,
)
from ..core.soe.services.soe_organizations_service import SoeOrganizationService
from ..core.soe.services.soe_user_service import SoeUserService
from .soe_repositories import get_soe_user_repository, get_soe_organization_repository


def get_soe_user_service(
    repo: SoeUserRepository = Depends(get_soe_user_repository),
) -> SoeUserService:
    return SoeUserService(repo)


def get_soe_organization_service(
    repo: SoeOrganizationRepository = Depends(get_soe_organization_repository),
) -> SoeOrganizationService:
    return SoeOrganizationService(repo)
