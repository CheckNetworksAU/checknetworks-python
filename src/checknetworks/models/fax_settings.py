from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.fax_settings_cover_page import FaxSettingsCoverPage





T = TypeVar("T", bound="FaxSettings")



@_attrs_define
class FaxSettings:
    """ Your fax domain and cover page, as Fax Settings in the portal.

        Attributes:
            domain (None | str): Your own fax domain. End users email faxes to `<number>@` the domain. We email received
                faxes and send results from it. Null for the platform's domain. Example: fax.example.com.au.
            cover_page (FaxSettingsCoverPage):
     """

    domain: None | str
    cover_page: FaxSettingsCoverPage
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.fax_settings_cover_page import FaxSettingsCoverPage # noqa: PLC0415
        domain: None | str
        domain = self.domain

        cover_page = self.cover_page.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "domain": domain,
            "coverPage": cover_page,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fax_settings_cover_page import FaxSettingsCoverPage # noqa: PLC0415
        d = dict(src_dict)
        def _parse_domain(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        domain = _parse_domain(d.pop("domain"))


        cover_page = FaxSettingsCoverPage.from_dict(d.pop("coverPage"))




        fax_settings = cls(
            domain=domain,
            cover_page=cover_page,
        )


        fax_settings.additional_properties = d
        return fax_settings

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
