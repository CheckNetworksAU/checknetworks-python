from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="NoAnswerForward")



@_attrs_define
class NoAnswerForward:
    """ A forward for a call the line does not answer: a ConditionalForward with how long the line rings first. Forwarding
    every call (`forwarding`) comes first. A forward that doesn't connect leaves the caller with the line's voicemail.
    Written out flat rather than as an allOf, which the .NET client's generator reads as a circular reference.

        Attributes:
            enabled (bool | Unset):
            destination (None | str | Unset): The number to forward to, 6 to 15 digits. Required to turn the forward on.
                Never 000, 112 or 106. Example: 0412345678.
            seconds (int | Unset): How long the line rings before the call is forwarded. Default: 20.
     """

    enabled: bool | Unset = UNSET
    destination: None | str | Unset = UNSET
    seconds: int | Unset = 20
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        destination: None | str | Unset
        if isinstance(self.destination, Unset):
            destination = UNSET
        else:
            destination = self.destination

        seconds = self.seconds


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if destination is not UNSET:
            field_dict["destination"] = destination
        if seconds is not UNSET:
            field_dict["seconds"] = seconds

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


        seconds = d.pop("seconds", UNSET)

        no_answer_forward = cls(
            enabled=enabled,
            destination=destination,
            seconds=seconds,
        )


        no_answer_forward.additional_properties = d
        return no_answer_forward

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
