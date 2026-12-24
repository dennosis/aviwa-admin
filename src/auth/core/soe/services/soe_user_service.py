from typing import List
from ..models.soe_user import SoeUser
from ..models.soe_user_action import SoeUserAction
from ..repositories.soe_user_repository import SoeUserRepository


class SoeUserService:

    AUTHORIZATION_LABEL: str = "Authorization"
    BEARER_LABEL: str = "Bearer"

    def __init__(self, repo: SoeUserRepository):
        self.repo = repo

    # TODO: rever essa estrutura com base no apidocs
    def get_soe_user(
        self,
        user_code: int,
        organization_acronym: str,
        enrollment: int,
        access_token: str,
    ) -> SoeUser:
        actions = self.get_actions(user_code, access_token)
        return SoeUser(
            user_code=user_code,
            organization_acronym=organization_acronym,
            enrollment=enrollment,
            actions=actions,
        )

    def get_actions(self, user_code: int, access_token: str) -> List[SoeUserAction]:
        headers = {self.AUTHORIZATION_LABEL: f"{self.BEARER_LABEL} {access_token}"}
        return self.repo.get_actions(user_code, headers)
