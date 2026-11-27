from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ResidentialLineVoicemail")



@_attrs_define
class ResidentialLineVoicemail:
    """ A residential line's mailbox. The PIN is the end user's own, set in the end-user portal or by phone, and is never
    read or set here.

        Attributes:
            enabled (bool | Unset): Whether unanswered calls go to the mailbox.
            email (None | str | Unset): Where each new message is emailed; null for none. Example: smith@example.com.
            attach_audio (bool | Unset): Attach the recording to the email. A line with no mailbox yet reads true. A new
                mailbox gets that value when it is turned on.
            delete_after_email (bool | Unset): Delete the message once it is emailed. It takes effect only with an `email`
                set. Without one it reads false.
     """

    enabled: bool | Unset = UNSET
    email: None | str | Unset = UNSET
    attach_audio: bool | Unset = UNSET
    delete_after_email: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        attach_audio = self.attach_audio

        delete_after_email = self.delete_after_email


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if email is not UNSET:
            field_dict["email"] = email
        if attach_audio is not UNSET:
            field_dict["attachAudio"] = attach_audio
        if delete_after_email is not UNSET:
            field_dict["deleteAfterEmail"] = delete_after_email

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))


        attach_audio = d.pop("attachAudio", UNSET)

        delete_after_email = d.pop("deleteAfterEmail", UNSET)

        residential_line_voicemail = cls(
            enabled=enabled,
            email=email,
            attach_audio=attach_audio,
            delete_after_email=delete_after_email,
        )


        residential_line_voicemail.additional_properties = d
        return residential_line_voicemail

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
