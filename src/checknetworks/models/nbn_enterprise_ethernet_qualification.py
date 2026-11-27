from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.site_restriction import SiteRestriction





T = TypeVar("T", bound="NbnEnterpriseEthernetQualification")



@_attrs_define
class NbnEnterpriseEthernetQualification:
    """ nbn's Enterprise Ethernet qualification, as Kinetix returns it. Each `siteRestriction` carries `status`,
    `supportingTechnology`, the EE boundaries in `supportingRelatedSiteBoundaries` (`region`, `zone`, `routeTypeZone`,
    `businessFibreZone`, `localPOI`, `onNetAvailability`, `poiId`) and the `fibreBuildCategory` in
    `supportingRelatedLocationFeatures`.

        Attributes:
            id (str): The nbn Location ID. Example: LOC000000000001.
            site_restriction (list[SiteRestriction] | Unset):
     """

    id: str
    site_restriction: list[SiteRestriction] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.site_restriction import SiteRestriction # noqa: PLC0415
        id = self.id

        site_restriction: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.site_restriction, Unset):
            site_restriction = []
            for site_restriction_item_data in self.site_restriction:
                site_restriction_item = site_restriction_item_data.to_dict()
                site_restriction.append(site_restriction_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
        })
        if site_restriction is not UNSET:
            field_dict["siteRestriction"] = site_restriction

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.site_restriction import SiteRestriction # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        _site_restriction = d.pop("siteRestriction", UNSET)
        site_restriction: list[SiteRestriction] | Unset = UNSET
        if _site_restriction is not UNSET:
            site_restriction = []
            for site_restriction_item_data in _site_restriction:
                site_restriction_item = SiteRestriction.from_dict(site_restriction_item_data)



                site_restriction.append(site_restriction_item)


        nbn_enterprise_ethernet_qualification = cls(
            id=id,
            site_restriction=site_restriction,
        )


        nbn_enterprise_ethernet_qualification.additional_properties = d
        return nbn_enterprise_ethernet_qualification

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
