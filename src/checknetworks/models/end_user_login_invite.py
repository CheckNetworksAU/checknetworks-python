from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_login_invite_role import check_end_user_login_invite_role
from ..models.end_user_login_invite_role import EndUserLoginInviteRole
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="EndUserLoginInvite")



@_attrs_define
class EndUserLoginInvite:
    """ An invite to the end user's portal that has not been accepted or revoked. An invite that ran out is listed with
    `expired` true. You can resend it.

        Attributes:
            id (UUID): The invite's public id.
            email (str):
            role (EndUserLoginInviteRole):
            expires_at (datetime.datetime | None | Unset):
            expired (bool | Unset):
     """

    id: UUID
    email: str
    role: EndUserLoginInviteRole
    expires_at: datetime.datetime | None | Unset = UNSET
    expired: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        email = self.email

        role: str = self.role

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        expired = self.expired


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "email": email,
            "role": role,
        })
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
        if expired is not UNSET:
            field_dict["expired"] = expired

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        email = d.pop("email")

        role = check_end_user_login_invite_role(d.pop("role"))




        def _parse_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)



                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expiresAt", UNSET))


        expired = d.pop("expired", UNSET)

        end_user_login_invite = cls(
            id=id,
            email=email,
            role=role,
            expires_at=expires_at,
            expired=expired,
        )


        end_user_login_invite.additional_properties = d
        return end_user_login_invite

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
