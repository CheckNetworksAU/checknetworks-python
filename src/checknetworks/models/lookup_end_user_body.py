from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.lookup_end_user_body_service_address_type_1 import LookupEndUserBodyServiceAddressType1





T = TypeVar("T", bound="LookupEndUserBody")



@_attrs_define
class LookupEndUserBody:
    """ 
        Attributes:
            name (None | str | Unset):  Example: Jane Citizen.
            email (None | str | Unset):  Example: jane@example.com.
            phone (None | str | Unset):  Example: 0400 000 001.
            abn (None | str | Unset):
            service_address (LookupEndUserBodyServiceAddressType1 | None | str | Unset): The service address, as text ("12
                Example Street, Brisbane City
                QLD 4000"), or `{"gnafId": "..."}` for one picked from
                `GET /addresses/search`.
     """

    name: None | str | Unset = UNSET
    email: None | str | Unset = UNSET
    phone: None | str | Unset = UNSET
    abn: None | str | Unset = UNSET
    service_address: LookupEndUserBodyServiceAddressType1 | None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.lookup_end_user_body_service_address_type_1 import LookupEndUserBodyServiceAddressType1 # noqa: PLC0415
        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        phone: None | str | Unset
        if isinstance(self.phone, Unset):
            phone = UNSET
        else:
            phone = self.phone

        abn: None | str | Unset
        if isinstance(self.abn, Unset):
            abn = UNSET
        else:
            abn = self.abn

        service_address: dict[str, Any] | None | str | Unset
        if isinstance(self.service_address, Unset):
            service_address = UNSET
        elif isinstance(self.service_address, LookupEndUserBodyServiceAddressType1):
            service_address = self.service_address.to_dict()
        else:
            service_address = self.service_address


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if email is not UNSET:
            field_dict["email"] = email
        if phone is not UNSET:
            field_dict["phone"] = phone
        if abn is not UNSET:
            field_dict["abn"] = abn
        if service_address is not UNSET:
            field_dict["serviceAddress"] = service_address

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.lookup_end_user_body_service_address_type_1 import LookupEndUserBodyServiceAddressType1 # noqa: PLC0415
        d = dict(src_dict)
        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))


        def _parse_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone = _parse_phone(d.pop("phone", UNSET))


        def _parse_abn(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        abn = _parse_abn(d.pop("abn", UNSET))


        def _parse_service_address(data: object) -> LookupEndUserBodyServiceAddressType1 | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                service_address_type_1 = LookupEndUserBodyServiceAddressType1.from_dict(data)



                return service_address_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LookupEndUserBodyServiceAddressType1 | None | str | Unset, data)

        service_address = _parse_service_address(d.pop("serviceAddress", UNSET))


        lookup_end_user_body = cls(
            name=name,
            email=email,
            phone=phone,
            abn=abn,
            service_address=service_address,
        )


        lookup_end_user_body.additional_properties = d
        return lookup_end_user_body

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
