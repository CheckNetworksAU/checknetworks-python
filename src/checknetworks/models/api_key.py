from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="ApiKey")



@_attrs_define
class ApiKey:
    """ The API key you called with. It shows the key's own details, never a secret and never another key. A key belongs to
    your account, not to the user who made it.

        Attributes:
            client_id (str): The key's client id, the one you send to `POST /oauth/token`. Example:
                9d4c2f1e-7b7a-4c55-9a77-0f3c1d2e4b6a.
            name (str):  Example: Provisioning.
            scopes (list[str]): The scopes the key may ask for. Example: ['account:read', 'data:read'].
            ip_allowlist (list[str]): The addresses and CIDR blocks the key may be used from. Empty is anywhere. Example:
                ['203.0.113.0/24'].
            expires_at (datetime.datetime | None): When the key stops working, in UTC. `null` for a key with no end date. An
                Owner or Admin sets it in the portal. We email the account's Owners 14 days and 1 day before.
            previous_secret_expires_at (datetime.datetime | None): While a rotation's overlap runs, when the old secret and
                its tokens stop working, in UTC. Otherwise `null`.
            last_used_at (datetime.datetime | None):
            created_at (datetime.datetime | None):
            updated_at (datetime.datetime | None):
            brand (None | Unset | UUID): The one brand the key is limited to, by its id from `GET /brands`. Null for a key
                that works for every brand.
     """

    client_id: str
    name: str
    scopes: list[str]
    ip_allowlist: list[str]
    expires_at: datetime.datetime | None
    previous_secret_expires_at: datetime.datetime | None
    last_used_at: datetime.datetime | None
    created_at: datetime.datetime | None
    updated_at: datetime.datetime | None
    brand: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        client_id = self.client_id

        name = self.name

        scopes = self.scopes



        ip_allowlist = self.ip_allowlist



        expires_at: None | str
        if isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        previous_secret_expires_at: None | str
        if isinstance(self.previous_secret_expires_at, datetime.datetime):
            previous_secret_expires_at = self.previous_secret_expires_at.isoformat()
        else:
            previous_secret_expires_at = self.previous_secret_expires_at

        last_used_at: None | str
        if isinstance(self.last_used_at, datetime.datetime):
            last_used_at = self.last_used_at.isoformat()
        else:
            last_used_at = self.last_used_at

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

        brand: None | str | Unset
        if isinstance(self.brand, Unset):
            brand = UNSET
        elif isinstance(self.brand, UUID):
            brand = str(self.brand)
        else:
            brand = self.brand


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "clientId": client_id,
            "name": name,
            "scopes": scopes,
            "ipAllowlist": ip_allowlist,
            "expiresAt": expires_at,
            "previousSecretExpiresAt": previous_secret_expires_at,
            "lastUsedAt": last_used_at,
            "createdAt": created_at,
            "updatedAt": updated_at,
        })
        if brand is not UNSET:
            field_dict["brand"] = brand

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        client_id = d.pop("clientId")

        name = d.pop("name")

        scopes = cast(list[str], d.pop("scopes"))


        ip_allowlist = cast(list[str], d.pop("ipAllowlist"))


        def _parse_expires_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)



                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        expires_at = _parse_expires_at(d.pop("expiresAt"))


        def _parse_previous_secret_expires_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_secret_expires_at_type_0 = datetime.datetime.fromisoformat(data)



                return previous_secret_expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        previous_secret_expires_at = _parse_previous_secret_expires_at(d.pop("previousSecretExpiresAt"))


        def _parse_last_used_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_used_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_used_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_used_at = _parse_last_used_at(d.pop("lastUsedAt"))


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


        def _parse_brand(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                brand_type_0 = UUID(data)



                return brand_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        brand = _parse_brand(d.pop("brand", UNSET))


        api_key = cls(
            client_id=client_id,
            name=name,
            scopes=scopes,
            ip_allowlist=ip_allowlist,
            expires_at=expires_at,
            previous_secret_expires_at=previous_secret_expires_at,
            last_used_at=last_used_at,
            created_at=created_at,
            updated_at=updated_at,
            brand=brand,
        )


        api_key.additional_properties = d
        return api_key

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
