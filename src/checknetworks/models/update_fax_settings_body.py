from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_fax_settings_body_cover_page import UpdateFaxSettingsBodyCoverPage





T = TypeVar("T", bound="UpdateFaxSettingsBody")



@_attrs_define
class UpdateFaxSettingsBody:
    """ 
        Attributes:
            domain (None | str | Unset):  Example: fax.example.com.au.
            cover_page (UpdateFaxSettingsBodyCoverPage | Unset):
     """

    domain: None | str | Unset = UNSET
    cover_page: UpdateFaxSettingsBodyCoverPage | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_fax_settings_body_cover_page import UpdateFaxSettingsBodyCoverPage # noqa: PLC0415
        domain: None | str | Unset
        if isinstance(self.domain, Unset):
            domain = UNSET
        else:
            domain = self.domain

        cover_page: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cover_page, Unset):
            cover_page = self.cover_page.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if domain is not UNSET:
            field_dict["domain"] = domain
        if cover_page is not UNSET:
            field_dict["coverPage"] = cover_page

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_fax_settings_body_cover_page import UpdateFaxSettingsBodyCoverPage # noqa: PLC0415
        d = dict(src_dict)
        def _parse_domain(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        domain = _parse_domain(d.pop("domain", UNSET))


        _cover_page = d.pop("coverPage", UNSET)
        cover_page: UpdateFaxSettingsBodyCoverPage | Unset
        if isinstance(_cover_page,  Unset):
            cover_page = UNSET
        else:
            cover_page = UpdateFaxSettingsBodyCoverPage.from_dict(_cover_page)




        update_fax_settings_body = cls(
            domain=domain,
            cover_page=cover_page,
        )


        update_fax_settings_body.additional_properties = d
        return update_fax_settings_body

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
