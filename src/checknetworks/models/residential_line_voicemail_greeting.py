from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.residential_line_voicemail_greeting_source_type_1 import check_residential_line_voicemail_greeting_source_type_1
from ..models.residential_line_voicemail_greeting_source_type_1 import ResidentialLineVoicemailGreetingSourceType1
from ..models.residential_line_voicemail_greeting_source_type_2_type_1 import check_residential_line_voicemail_greeting_source_type_2_type_1
from ..models.residential_line_voicemail_greeting_source_type_2_type_1 import ResidentialLineVoicemailGreetingSourceType2Type1
from ..models.residential_line_voicemail_greeting_source_type_3_type_1 import check_residential_line_voicemail_greeting_source_type_3_type_1
from ..models.residential_line_voicemail_greeting_source_type_3_type_1 import ResidentialLineVoicemailGreetingSourceType3Type1
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ResidentialLineVoicemailGreeting")



@_attrs_define
class ResidentialLineVoicemailGreeting:
    """ A residential line's personal voicemail greeting.

        Attributes:
            source (None | ResidentialLineVoicemailGreetingSourceType1 | ResidentialLineVoicemailGreetingSourceType2Type1 |
                ResidentialLineVoicemailGreetingSourceType3Type1 | Unset): `upload` for a greeting uploaded through the API or a
                portal, `phone` for one the end user recorded from *97, null when callers hear the standard prompt. Example:
                upload.
            filename (None | str | Unset): The uploaded file's name, for an uploaded greeting. Example: greeting.wav.
     """

    source: None | ResidentialLineVoicemailGreetingSourceType1 | ResidentialLineVoicemailGreetingSourceType2Type1 | ResidentialLineVoicemailGreetingSourceType3Type1 | Unset = UNSET
    filename: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        elif isinstance(self.source, str):
            source = self.source
        elif isinstance(self.source, str):
            source = self.source
        elif isinstance(self.source, str):
            source = self.source
        else:
            source = self.source

        filename: None | str | Unset
        if isinstance(self.filename, Unset):
            filename = UNSET
        else:
            filename = self.filename


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if source is not UNSET:
            field_dict["source"] = source
        if filename is not UNSET:
            field_dict["filename"] = filename

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_source(data: object) -> None | ResidentialLineVoicemailGreetingSourceType1 | ResidentialLineVoicemailGreetingSourceType2Type1 | ResidentialLineVoicemailGreetingSourceType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_type_1 = check_residential_line_voicemail_greeting_source_type_1(data)



                return source_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_type_2_type_1 = check_residential_line_voicemail_greeting_source_type_2_type_1(data)



                return source_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_type_3_type_1 = check_residential_line_voicemail_greeting_source_type_3_type_1(data)



                return source_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ResidentialLineVoicemailGreetingSourceType1 | ResidentialLineVoicemailGreetingSourceType2Type1 | ResidentialLineVoicemailGreetingSourceType3Type1 | Unset, data)

        source = _parse_source(d.pop("source", UNSET))


        def _parse_filename(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filename = _parse_filename(d.pop("filename", UNSET))


        residential_line_voicemail_greeting = cls(
            source=source,
            filename=filename,
        )


        residential_line_voicemail_greeting.additional_properties = d
        return residential_line_voicemail_greeting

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
