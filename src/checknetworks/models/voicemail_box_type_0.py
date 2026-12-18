from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="VoicemailBoxType0")



@_attrs_define
class VoicemailBoxType0:
    """ The mailbox a `voicemail` route records to, on your account. Each message is emailed, with its recording, to every
    address in `emails`, and sends `voice.voicemail.received` with the number as `serviceId`. Null on every other route
    type. Sent with a route that already records to a mailbox, it changes that mailbox: leave `emails` out to keep the
    addresses, and `pin` out to keep the PIN. A new mailbox needs `emails`.

        Attributes:
            emails (list[str] | Unset): Where each message is emailed, one to five addresses. Example:
                ['reception@example.com'].
            pin (None | str | Unset): The mailbox PIN, 4 to 8 digits. A read never returns it. A new mailbox sent without
                one gets a PIN nobody knows. Example: 2468.
            pin_set (bool | Unset): Whether the mailbox has a PIN you set. False while it has only the one we set.
     """

    emails: list[str] | Unset = UNSET
    pin: None | str | Unset = UNSET
    pin_set: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        emails: list[str] | Unset = UNSET
        if not isinstance(self.emails, Unset):
            emails = self.emails



        pin: None | str | Unset
        if isinstance(self.pin, Unset):
            pin = UNSET
        else:
            pin = self.pin

        pin_set = self.pin_set


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if emails is not UNSET:
            field_dict["emails"] = emails
        if pin is not UNSET:
            field_dict["pin"] = pin
        if pin_set is not UNSET:
            field_dict["pinSet"] = pin_set

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        emails = cast(list[str], d.pop("emails", UNSET))


        def _parse_pin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pin = _parse_pin(d.pop("pin", UNSET))


        pin_set = d.pop("pinSet", UNSET)

        voicemail_box_type_0 = cls(
            emails=emails,
            pin=pin,
            pin_set=pin_set,
        )


        voicemail_box_type_0.additional_properties = d
        return voicemail_box_type_0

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
