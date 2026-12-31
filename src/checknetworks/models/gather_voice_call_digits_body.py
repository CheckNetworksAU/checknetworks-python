from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GatherVoiceCallDigitsBody")



@_attrs_define
class GatherVoiceCallDigitsBody:
    """ 
        Attributes:
            audio_url (None | str | Unset): A prompt to play first, with the rules of `play`.
            min_digits (int | Unset): The fewest digits before a terminator counts. Default: 1.
            max_digits (int | Unset): The most digits to collect. Not less than `minDigits`. Default: 128.
            terminators (str | Unset): The keys that end it. Empty for none. Default: '#'.
            timeout_seconds (int | Unset): How long to wait for the first key, once the prompt has ended. Default: 30.
            inter_digit_seconds (int | Unset): How long to wait for each key after that. Default: 5.
     """

    audio_url: None | str | Unset = UNSET
    min_digits: int | Unset = 1
    max_digits: int | Unset = 128
    terminators: str | Unset = '#'
    timeout_seconds: int | Unset = 30
    inter_digit_seconds: int | Unset = 5
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        audio_url: None | str | Unset
        if isinstance(self.audio_url, Unset):
            audio_url = UNSET
        else:
            audio_url = self.audio_url

        min_digits = self.min_digits

        max_digits = self.max_digits

        terminators = self.terminators

        timeout_seconds = self.timeout_seconds

        inter_digit_seconds = self.inter_digit_seconds


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if audio_url is not UNSET:
            field_dict["audioUrl"] = audio_url
        if min_digits is not UNSET:
            field_dict["minDigits"] = min_digits
        if max_digits is not UNSET:
            field_dict["maxDigits"] = max_digits
        if terminators is not UNSET:
            field_dict["terminators"] = terminators
        if timeout_seconds is not UNSET:
            field_dict["timeoutSeconds"] = timeout_seconds
        if inter_digit_seconds is not UNSET:
            field_dict["interDigitSeconds"] = inter_digit_seconds

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_audio_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        audio_url = _parse_audio_url(d.pop("audioUrl", UNSET))


        min_digits = d.pop("minDigits", UNSET)

        max_digits = d.pop("maxDigits", UNSET)

        terminators = d.pop("terminators", UNSET)

        timeout_seconds = d.pop("timeoutSeconds", UNSET)

        inter_digit_seconds = d.pop("interDigitSeconds", UNSET)

        gather_voice_call_digits_body = cls(
            audio_url=audio_url,
            min_digits=min_digits,
            max_digits=max_digits,
            terminators=terminators,
            timeout_seconds=timeout_seconds,
            inter_digit_seconds=inter_digit_seconds,
        )


        gather_voice_call_digits_body.additional_properties = d
        return gather_voice_call_digits_body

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
