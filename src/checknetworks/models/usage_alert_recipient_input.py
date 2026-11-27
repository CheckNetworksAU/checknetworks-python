from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="UsageAlertRecipientInput")



@_attrs_define
class UsageAlertRecipientInput:
    """ One recipient. Send `email` or `mobile`, not both. A mobile may be written in any usual form, such as `0491 570 006`
    or `+61491570006`. One that is not an Australian mobile answers `422`.

        Attributes:
            email (str | Unset):  Example: noc@example.com.
            mobile (str | Unset):  Example: 0491 570 006.
     """

    email: str | Unset = UNSET
    mobile: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        email = self.email

        mobile = self.mobile


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if email is not UNSET:
            field_dict["email"] = email
        if mobile is not UNSET:
            field_dict["mobile"] = mobile

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email", UNSET)

        mobile = d.pop("mobile", UNSET)

        usage_alert_recipient_input = cls(
            email=email,
            mobile=mobile,
        )


        usage_alert_recipient_input.additional_properties = d
        return usage_alert_recipient_input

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
