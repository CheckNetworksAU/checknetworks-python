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
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="AccountInvite")



@_attrs_define
class AccountInvite:
    """ An open invitation to a staff login on your account. Accepting it makes the login. Partner invitations are under
    `/partners/invites`.

        Attributes:
            brands (list[UUID] | None): The brands the person has, by their ids from `GET /brands`. Null for every brand,
                new ones included. Example: ['0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10'].
            id (str): The invitation's id. Example: 5b0c8e64-3f0f-4a36-a3b4-6a1f5d0c9e21.
            email (str):  Example: ivy@example.com.
            role (AccountInviteRole): The role the login gets on accepting.
            status (AccountInviteStatus): `expired` once its link no longer works. Resend it for a fresh link.
            expires_at (datetime.datetime):
            created_at (datetime.datetime | None):
            updated_at (datetime.datetime | None):
            first_name (None | str | Unset): Who is invited. They can correct it when they accept. Null when the invitation
                was sent without a name. Example: Ivy.
            last_name (None | str | Unset):  Example: Nguyen.
     """

    brands: list[UUID] | None
    id: str
    email: str
    role: AccountInviteRole
    status: AccountInviteStatus
    expires_at: datetime.datetime
    created_at: datetime.datetime | None
    updated_at: datetime.datetime | None
    first_name: None | str | Unset = UNSET
    last_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        brands: list[str] | None
        if isinstance(self.brands, list):
            brands = []
            for componentsschemas_person_brands_type_0_item_data in self.brands:
                componentsschemas_person_brands_type_0_item = str(componentsschemas_person_brands_type_0_item_data)
                brands.append(componentsschemas_person_brands_type_0_item)


        else:
            brands = self.brands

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

        first_name: None | str | Unset
        if isinstance(self.first_name, Unset):
            first_name = UNSET
        else:
            first_name = self.first_name

        last_name: None | str | Unset
        if isinstance(self.last_name, Unset):
            last_name = UNSET
        else:
            last_name = self.last_name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "brands": brands,
            "id": id,
            "email": email,
            "role": role,
            "status": status,
            "expiresAt": expires_at,
            "createdAt": created_at,
            "updatedAt": updated_at,
        })
        if first_name is not UNSET:
            field_dict["firstName"] = first_name
        if last_name is not UNSET:
            field_dict["lastName"] = last_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_brands(data: object) -> list[UUID] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                componentsschemas_person_brands_type_0 = []
                _componentsschemas_person_brands_type_0 = data
                for componentsschemas_person_brands_type_0_item_data in (_componentsschemas_person_brands_type_0):
                    componentsschemas_person_brands_type_0_item = UUID(componentsschemas_person_brands_type_0_item_data)



                    componentsschemas_person_brands_type_0.append(componentsschemas_person_brands_type_0_item)

                return componentsschemas_person_brands_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None, data)

        brands = _parse_brands(d.pop("brands"))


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


        def _parse_first_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        first_name = _parse_first_name(d.pop("firstName", UNSET))


        def _parse_last_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_name = _parse_last_name(d.pop("lastName", UNSET))


        account_invite = cls(
            brands=brands,
            id=id,
            email=email,
            role=role,
            status=status,
            expires_at=expires_at,
            created_at=created_at,
            updated_at=updated_at,
            first_name=first_name,
            last_name=last_name,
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
