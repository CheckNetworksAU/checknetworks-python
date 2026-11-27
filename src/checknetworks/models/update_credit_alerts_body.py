from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_credit_alerts_body_channels_item import check_update_credit_alerts_body_channels_item
from ..models.update_credit_alerts_body_channels_item import UpdateCreditAlertsBodyChannelsItem
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateCreditAlertsBody")



@_attrs_define
class UpdateCreditAlertsBody:
    """ 
        Attributes:
            enabled (bool | Unset):
            thresholds (list[int] | Unset):
            channels (list[UpdateCreditAlertsBodyChannelsItem] | Unset):
     """

    enabled: bool | Unset = UNSET
    thresholds: list[int] | Unset = UNSET
    channels: list[UpdateCreditAlertsBodyChannelsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        thresholds: list[int] | Unset = UNSET
        if not isinstance(self.thresholds, Unset):
            thresholds = self.thresholds



        channels: list[str] | Unset = UNSET
        if not isinstance(self.channels, Unset):
            channels = []
            for channels_item_data in self.channels:
                channels_item: str = channels_item_data
                channels.append(channels_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if thresholds is not UNSET:
            field_dict["thresholds"] = thresholds
        if channels is not UNSET:
            field_dict["channels"] = channels

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        thresholds = cast(list[int], d.pop("thresholds", UNSET))


        _channels = d.pop("channels", UNSET)
        channels: list[UpdateCreditAlertsBodyChannelsItem] | Unset = UNSET
        if _channels is not UNSET:
            channels = []
            for channels_item_data in _channels:
                channels_item = check_update_credit_alerts_body_channels_item(channels_item_data)



                channels.append(channels_item)


        update_credit_alerts_body = cls(
            enabled=enabled,
            thresholds=thresholds,
            channels=channels,
        )


        update_credit_alerts_body.additional_properties = d
        return update_credit_alerts_body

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
