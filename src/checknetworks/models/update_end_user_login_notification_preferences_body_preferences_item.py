from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="UpdateEndUserLoginNotificationPreferencesBodyPreferencesItem")



@_attrs_define
class UpdateEndUserLoginNotificationPreferencesBodyPreferencesItem:
    """ 
        Attributes:
            type_ (str): The notice's `type`, as the read lists it. Each at most once. Example: billing.invoice_issued.
            channel (str): One of the notice's `channels`, or `none` to turn it off. Example: none.
     """

    type_: str
    channel: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        channel = self.channel


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "channel": channel,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type")

        channel = d.pop("channel")

        update_end_user_login_notification_preferences_body_preferences_item = cls(
            type_=type_,
            channel=channel,
        )


        update_end_user_login_notification_preferences_body_preferences_item.additional_properties = d
        return update_end_user_login_notification_preferences_body_preferences_item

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
