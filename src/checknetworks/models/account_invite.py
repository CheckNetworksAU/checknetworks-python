from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.account_invite_role import AccountInviteRole
from ..models.account_invite_role import check_account_invite_role
from ..models.account_invite_status import AccountInviteStatus
from ..models.account_invite_status import check_account_invite_status
from typing import cast
import datetime






T = TypeVar("T", bound="AccountInvite")



@_attrs_define
class AccountInvite:
    """ An open invitation to a staff login on your account. Accepting it makes the login. Partner invitations are under
    `/partners/invites`.

        Attributes:
            id (str): The invitation's id. Example: 5b0c8e64-3f0f-4a36-a3b4-6a1f5d0c9e21.
            email (str):  Example: ivy@example.com.
            role (AccountInviteRole): The role the login gets on accepting.
            status (AccountInviteStatus): `expired` once its link no longer works. Resend it for a fresh link.
            expires_at (datetime.datetime):
            created_at (datetime.datetime | None):
            updated_at (datetime.datetime | None):
     """

    id: str
    email: str
    role: AccountInviteRole
    status: AccountInviteStatus
    expires_at: datetime.datetime
    created_at: datetime.datetime | None
    updated_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        email = self.email

        role: str = self.role

        status: str = self.status

        expires_at = self.expires_at.isoformat()

        created_at: None | str
        if isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "email": email,
            "role": role,
            "status": status,
            "expiresAt": expires_at,
            "createdAt": created_at,
            "updatedAt": updated_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        email = d.pop("email")

        role = check_account_invite_role(d.pop("role"))




        status = check_account_invite_status(d.pop("status"))




        expires_at = datetime.datetime.fromisoformat(d.pop("expiresAt"))




        def _parse_created_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        created_at = _parse_created_at(d.pop("createdAt"))


        def _parse_updated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))


        account_invite = cls(
            id=id,
            email=email,
            role=role,
            status=status,
            expires_at=expires_at,
            created_at=created_at,
            updated_at=updated_at,
        )


        account_invite.additional_properties = d
        return account_invite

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
