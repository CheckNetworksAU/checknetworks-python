from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="FaxPlanAddressesReceiveAtItem")



@_attrs_define
class FaxPlanAddressesReceiveAtItem:
    """ 
        Attributes:
            number (str): The number, as E.164 digits. Example: 61255500123.
            emails (list[str]): Where a fax received on the number can be emailed: the address of each Fax to Email route in
                its routing, a time of day window, a failover or a fallback included. A fax goes to the one that is live when it
                arrives. It is empty when no route is Fax to Email, and when the end user reads their faxes in their portal
                instead of by email. Example: ['office@example.com'].
     """

    number: str
    emails: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        number = self.number

        emails = self.emails




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "number": number,
            "emails": emails,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        number = d.pop("number")

        emails = cast(list[str], d.pop("emails"))


        fax_plan_addresses_receive_at_item = cls(
            number=number,
            emails=emails,
        )


        fax_plan_addresses_receive_at_item.additional_properties = d
        return fax_plan_addresses_receive_at_item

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
