from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_account_user_response_202_result_role import check_create_account_user_response_202_result_role
from ..models.create_account_user_response_202_result_role import CreateAccountUserResponse202ResultRole
from ..models.create_account_user_response_202_result_status import check_create_account_user_response_202_result_status
from ..models.create_account_user_response_202_result_status import CreateAccountUserResponse202ResultStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="CreateAccountUserResponse202Result")



@_attrs_define
class CreateAccountUserResponse202Result:
    """ The pending invitation. It has no user id yet. The login exists once the invitation is accepted, and then has its
    own `id` in `GET /account/users`.

        Attributes:
            invite_id (UUID | Unset): The invitation's id, as `/account/invites/{inviteId}` takes it to resend or revoke it.
            email (str | Unset):
            role (CreateAccountUserResponse202ResultRole | Unset):
            status (CreateAccountUserResponse202ResultStatus | Unset): Always `pending`. The invitation has not been
                accepted.
            expires_at (datetime.datetime | Unset): When the invitation lapses unaccepted, in UTC.
     """

    invite_id: UUID | Unset = UNSET
    email: str | Unset = UNSET
    role: CreateAccountUserResponse202ResultRole | Unset = UNSET
    status: CreateAccountUserResponse202ResultStatus | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        invite_id: str | Unset = UNSET
        if not isinstance(self.invite_id, Unset):
            invite_id = str(self.invite_id)

        email = self.email

        role: str | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role


        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if invite_id is not UNSET:
            field_dict["inviteId"] = invite_id
        if email is not UNSET:
            field_dict["email"] = email
        if role is not UNSET:
            field_dict["role"] = role
        if status is not UNSET:
            field_dict["status"] = status
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _invite_id = d.pop("inviteId", UNSET)
        invite_id: UUID | Unset
        if isinstance(_invite_id,  Unset):
            invite_id = UNSET
        else:
            invite_id = UUID(_invite_id)




        email = d.pop("email", UNSET)

        _role = d.pop("role", UNSET)
        role: CreateAccountUserResponse202ResultRole | Unset
        if isinstance(_role,  Unset):
            role = UNSET
        else:
            role = check_create_account_user_response_202_result_role(_role)




        _status = d.pop("status", UNSET)
        status: CreateAccountUserResponse202ResultStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_create_account_user_response_202_result_status(_status)




        _expires_at = d.pop("expiresAt", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at,  Unset):
            expires_at = UNSET
        else:
            expires_at = datetime.datetime.fromisoformat(_expires_at)




        create_account_user_response_202_result = cls(
            invite_id=invite_id,
            email=email,
            role=role,
            status=status,
            expires_at=expires_at,
        )


        create_account_user_response_202_result.additional_properties = d
        return create_account_user_response_202_result

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
