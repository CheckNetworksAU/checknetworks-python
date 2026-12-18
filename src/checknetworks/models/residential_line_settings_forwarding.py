from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ResidentialLineSettingsForwarding")



@_attrs_define
class ResidentialLineSettingsForwarding:
    """ Forward every call to another number.

        Attributes:
            enabled (bool | Unset):
            destination (None | str | Unset): The number calls are forwarded to, 6 to 15 digits. Required to turn forwarding
                on. Null while forwarding is off. An Australian number comes back in national form (`0412345678`, `131234`,
                `1300123456`) however it was sent; another country's number comes back in international form without `0011`
                (`64211234567`). It is never 000, 112 or 106, in any form (`0061000`, `1831112`). That is a `422`, "Calls can’t
                be diverted to an emergency number (000, 112 or 106)." Example: 0412345678.
     """

    enabled: bool | Unset = UNSET
    destination: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        destination: None | str | Unset
        if isinstance(self.destination, Unset):
            destination = UNSET
        else:
            destination = self.destination


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if destination is not UNSET:
            field_dict["destination"] = destination

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        def _parse_destination(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        destination = _parse_destination(d.pop("destination", UNSET))


        residential_line_settings_forwarding = cls(
            enabled=enabled,
            destination=destination,
        )


        residential_line_settings_forwarding.additional_properties = d
        return residential_line_settings_forwarding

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
