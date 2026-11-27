from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="FaxSettingsCoverPage")



@_attrs_define
class FaxSettingsCoverPage:
    """ 
        Attributes:
            enabled (bool): Whether a cover page goes ahead of each fax sent. It counts as a page sent, and we bill it as
                one.
            company (None | str): The company name on the cover page. Example: Harbour Medical.
            footer (None | str): The line at the foot of the cover page. Example: This fax is confidential..
     """

    enabled: bool
    company: None | str
    footer: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        company: None | str
        company = self.company

        footer: None | str
        footer = self.footer


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "enabled": enabled,
            "company": company,
            "footer": footer,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled")

        def _parse_company(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        company = _parse_company(d.pop("company"))


        def _parse_footer(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        footer = _parse_footer(d.pop("footer"))


        fax_settings_cover_page = cls(
            enabled=enabled,
            company=company,
            footer=footer,
        )


        fax_settings_cover_page.additional_properties = d
        return fax_settings_cover_page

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
