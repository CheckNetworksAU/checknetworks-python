from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.usage_alert_recipient_type import check_usage_alert_recipient_type
from ..models.usage_alert_recipient_type import UsageAlertRecipientType
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="UsageAlertRecipient")



@_attrs_define
class UsageAlertRecipient:
    """ One person a usage alert goes to, by email or by SMS. Each alert has its own list.

        Attributes:
            id (UUID): The recipient's public id. Example: 8d2f4a71-6c3e-4b95-a0d8-5e1b7c9f2a46.
            type_ (UsageAlertRecipientType):
            email (None | str):  Example: noc@example.com.
            mobile (None | str): An Australian mobile, as stored (E.164 digits without the `+`). Example: 61491570006.
     """

    id: UUID
    type_: UsageAlertRecipientType
    email: None | str
    mobile: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        type_: str = self.type_

        email: None | str
        email = self.email

        mobile: None | str
        mobile = self.mobile


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "type": type_,
            "email": email,
            "mobile": mobile,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        type_ = check_usage_alert_recipient_type(d.pop("type"))




        def _parse_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        email = _parse_email(d.pop("email"))


        def _parse_mobile(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        mobile = _parse_mobile(d.pop("mobile"))


        usage_alert_recipient = cls(
            id=id,
            type_=type_,
            email=email,
            mobile=mobile,
        )


        usage_alert_recipient.additional_properties = d
        return usage_alert_recipient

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
