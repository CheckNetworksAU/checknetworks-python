from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="AppointmentReference")



@_attrs_define
class AppointmentReference:
    """ 
        Attributes:
            href (str | Unset): Hyperlink to access the appointment
            id (str | Unset): NBN ID for the appointment.
            referred_type (str | Unset): Indicates the (class) type of resource.
     """

    href: str | Unset = UNSET
    id: str | Unset = UNSET
    referred_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        href = self.href

        id = self.id

        referred_type = self.referred_type


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if href is not UNSET:
            field_dict["href"] = href
        if id is not UNSET:
            field_dict["id"] = id
        if referred_type is not UNSET:
            field_dict["@referredType"] = referred_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        href = d.pop("href", UNSET)

        id = d.pop("id", UNSET)

        referred_type = d.pop("@referredType", UNSET)

        appointment_reference = cls(
            href=href,
            id=id,
            referred_type=referred_type,
        )


        appointment_reference.additional_properties = d
        return appointment_reference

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
