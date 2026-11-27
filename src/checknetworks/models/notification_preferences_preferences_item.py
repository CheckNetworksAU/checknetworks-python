from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="NotificationPreferencesPreferencesItem")



@_attrs_define
class NotificationPreferencesPreferencesItem:
    """ 
        Attributes:
            type_ (str):  Example: invoice_issued.
            label (str):  Example: Invoice issued.
            group (str):  Example: Billing.
            channels (list[str]): The channels this notice can use.
            channel (str): The channel chosen, or `none` for a notice turned off.
     """

    type_: str
    label: str
    group: str
    channels: list[str]
    channel: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        label = self.label

        group = self.group

        channels = self.channels



        channel = self.channel


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "label": label,
            "group": group,
            "channels": channels,
            "channel": channel,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type")

        label = d.pop("label")

        group = d.pop("group")

        channels = cast(list[str], d.pop("channels"))


        channel = d.pop("channel")

        notification_preferences_preferences_item = cls(
            type_=type_,
            label=label,
            group=group,
            channels=channels,
            channel=channel,
        )


        notification_preferences_preferences_item.additional_properties = d
        return notification_preferences_preferences_item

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
