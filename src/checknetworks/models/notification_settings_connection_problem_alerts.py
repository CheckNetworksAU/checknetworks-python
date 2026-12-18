from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="NotificationSettingsConnectionProblemAlerts")



@_attrs_define
class NotificationSettingsConnectionProblemAlerts:
    """ The daily connection problem alert lists every live data service that dropped at least this many times in 24 hours.
    Each user turns the alert on in their own notification preferences in the portal.

        Attributes:
            min_dropouts (int | None): The number you set, or null for the default. Example: 5.
            effective_min_dropouts (int): The number in use, your own or the default, 10. Example: 5.
     """

    min_dropouts: int | None
    effective_min_dropouts: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        min_dropouts: int | None
        min_dropouts = self.min_dropouts

        effective_min_dropouts = self.effective_min_dropouts


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "minDropouts": min_dropouts,
            "effectiveMinDropouts": effective_min_dropouts,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_min_dropouts(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        min_dropouts = _parse_min_dropouts(d.pop("minDropouts"))


        effective_min_dropouts = d.pop("effectiveMinDropouts")

        notification_settings_connection_problem_alerts = cls(
            min_dropouts=min_dropouts,
            effective_min_dropouts=effective_min_dropouts,
        )


        notification_settings_connection_problem_alerts.additional_properties = d
        return notification_settings_connection_problem_alerts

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
