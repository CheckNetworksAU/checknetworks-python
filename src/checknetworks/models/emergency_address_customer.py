from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="EmergencyAddressCustomer")



@_attrs_define
class EmergencyAddressCustomer:
    """ 
        Attributes:
            name1 (str | Unset): The customer's surname or business name, up to 40 characters. On an `NZ` address it is the
                name on the customer's bill, up to 80.
            name2 (None | str | Unset): The customer's given names. Required when `listing.usageCode` is `R` (residential).
            long_name (None | str | Unset):
            title (None | str | Unset): The customer's title, such as `Ms`. Required when `listing.usageCode` is `R`
                (residential).
            contact_name_1 (None | str | Unset): Who emergency services contact at the site. Required on an Australian
                address; null on a New Zealand one, which holds no contact.
            contact_name_2 (None | str | Unset):
            contact_number (None | str | Unset): The contact's number. Required on an Australian address; null on a New
                Zealand one.
     """

    name1: str | Unset = UNSET
    name2: None | str | Unset = UNSET
    long_name: None | str | Unset = UNSET
    title: None | str | Unset = UNSET
    contact_name_1: None | str | Unset = UNSET
    contact_name_2: None | str | Unset = UNSET
    contact_number: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name1 = self.name1

        name2: None | str | Unset
        if isinstance(self.name2, Unset):
            name2 = UNSET
        else:
            name2 = self.name2

        long_name: None | str | Unset
        if isinstance(self.long_name, Unset):
            long_name = UNSET
        else:
            long_name = self.long_name

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        contact_name_1: None | str | Unset
        if isinstance(self.contact_name_1, Unset):
            contact_name_1 = UNSET
        else:
            contact_name_1 = self.contact_name_1

        contact_name_2: None | str | Unset
        if isinstance(self.contact_name_2, Unset):
            contact_name_2 = UNSET
        else:
            contact_name_2 = self.contact_name_2

        contact_number: None | str | Unset
        if isinstance(self.contact_number, Unset):
            contact_number = UNSET
        else:
            contact_number = self.contact_number


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name1 is not UNSET:
            field_dict["name1"] = name1
        if name2 is not UNSET:
            field_dict["name2"] = name2
        if long_name is not UNSET:
            field_dict["longName"] = long_name
        if title is not UNSET:
            field_dict["title"] = title
        if contact_name_1 is not UNSET:
            field_dict["contactName1"] = contact_name_1
        if contact_name_2 is not UNSET:
            field_dict["contactName2"] = contact_name_2
        if contact_number is not UNSET:
            field_dict["contactNumber"] = contact_number

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name1 = d.pop("name1", UNSET)

        def _parse_name2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name2 = _parse_name2(d.pop("name2", UNSET))


        def _parse_long_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        long_name = _parse_long_name(d.pop("longName", UNSET))


        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))


        def _parse_contact_name_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_name_1 = _parse_contact_name_1(d.pop("contactName1", UNSET))


        def _parse_contact_name_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_name_2 = _parse_contact_name_2(d.pop("contactName2", UNSET))


        def _parse_contact_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_number = _parse_contact_number(d.pop("contactNumber", UNSET))


        emergency_address_customer = cls(
            name1=name1,
            name2=name2,
            long_name=long_name,
            title=title,
            contact_name_1=contact_name_1,
            contact_name_2=contact_name_2,
            contact_number=contact_number,
        )


        emergency_address_customer.additional_properties = d
        return emergency_address_customer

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
