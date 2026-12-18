from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="PortalBrandingLogos")



@_attrs_define
class PortalBrandingLogos:
    """ Where to download each logo (with your token), or null when none is
    set.

        Attributes:
            light (None | str): The main logo, also the logo on your end users' invoices.
            dark (None | str): The logo shown in dark mode.
            status (None | str): Your status page's own logo, for a white header. Null uses the
                main logo. Set it with the `status` variant.
            status_dark (None | str): Your status page's logo for a header background that takes white
                text. Null uses the dark-mode logo, then the status page's logo.
                Set it with the `status-dark` variant.
     """

    light: None | str
    dark: None | str
    status: None | str
    status_dark: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        light: None | str
        light = self.light

        dark: None | str
        dark = self.dark

        status: None | str
        status = self.status

        status_dark: None | str
        status_dark = self.status_dark


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "light": light,
            "dark": dark,
            "status": status,
            "statusDark": status_dark,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_light(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        light = _parse_light(d.pop("light"))


        def _parse_dark(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        dark = _parse_dark(d.pop("dark"))


        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))


        def _parse_status_dark(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status_dark = _parse_status_dark(d.pop("statusDark"))


        portal_branding_logos = cls(
            light=light,
            dark=dark,
            status=status,
            status_dark=status_dark,
        )


        portal_branding_logos.additional_properties = d
        return portal_branding_logos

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
