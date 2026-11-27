from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.port_order_contact_type_0_type_type_1 import check_port_order_contact_type_0_type_type_1
from ..models.port_order_contact_type_0_type_type_1 import PortOrderContactType0TypeType1
from ..models.port_order_contact_type_0_type_type_2_type_1 import check_port_order_contact_type_0_type_type_2_type_1
from ..models.port_order_contact_type_0_type_type_2_type_1 import PortOrderContactType0TypeType2Type1
from ..models.port_order_contact_type_0_type_type_3_type_1 import check_port_order_contact_type_0_type_type_3_type_1
from ..models.port_order_contact_type_0_type_type_3_type_1 import PortOrderContactType0TypeType3Type1
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PortOrderContactType0")



@_attrs_define
class PortOrderContactType0:
    """ Who we email about a port-in. Null on a port-out.

        Attributes:
            name (None | str | Unset):
            number (None | str | Unset):
            email (None | str | Unset):
            type_ (None | PortOrderContactType0TypeType1 | PortOrderContactType0TypeType2Type1 |
                PortOrderContactType0TypeType3Type1 | Unset): `sp` the service provider, `cr` the customer's representative.
     """

    name: None | str | Unset = UNSET
    number: None | str | Unset = UNSET
    email: None | str | Unset = UNSET
    type_: None | PortOrderContactType0TypeType1 | PortOrderContactType0TypeType2Type1 | PortOrderContactType0TypeType3Type1 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        number: None | str | Unset
        if isinstance(self.number, Unset):
            number = UNSET
        else:
            number = self.number

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        elif isinstance(self.type_, str):
            type_ = self.type_
        elif isinstance(self.type_, str):
            type_ = self.type_
        elif isinstance(self.type_, str):
            type_ = self.type_
        else:
            type_ = self.type_


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if number is not UNSET:
            field_dict["number"] = number
        if email is not UNSET:
            field_dict["email"] = email
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        number = _parse_number(d.pop("number", UNSET))


        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))


        def _parse_type_(data: object) -> None | PortOrderContactType0TypeType1 | PortOrderContactType0TypeType2Type1 | PortOrderContactType0TypeType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                type_type_1 = check_port_order_contact_type_0_type_type_1(data)



                return type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                type_type_2_type_1 = check_port_order_contact_type_0_type_type_2_type_1(data)



                return type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                type_type_3_type_1 = check_port_order_contact_type_0_type_type_3_type_1(data)



                return type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PortOrderContactType0TypeType1 | PortOrderContactType0TypeType2Type1 | PortOrderContactType0TypeType3Type1 | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))


        port_order_contact_type_0 = cls(
            name=name,
            number=number,
            email=email,
            type_=type_,
        )


        port_order_contact_type_0.additional_properties = d
        return port_order_contact_type_0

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
