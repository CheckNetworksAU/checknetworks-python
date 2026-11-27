from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.nbn_site_restriction_error import NbnSiteRestrictionError
  from ..models.site_restriction import SiteRestriction





T = TypeVar("T", bound="ServiceQualification")



@_attrs_define
class ServiceQualification:
    """ nbn's single-site qualification, as Kinetix returns it.

        Attributes:
            id (str): A string. Unique identifier of a place - Must be a geographicAddress id or GeographicLocation id or
                GeographicSite id.
            external_id (str | Unset): If RSP include their system reference id on requests it will be echoed back on
                response.
            href (str | Unset): Link to this qualification on this API.
            site_restriction (list[SiteRestriction] | Unset):
            termination_error (NbnSiteRestrictionError | Unset): nbn's refusal of a qualification item, as nbn sends it. On
                a Service Transfer check, the reason the `serviceRef` did not validate:

                 - RJ002003 - The provided AVC does not exist: {AVC}
                 - RJ002004 - The provided AVC has recently been disconnected: {AVC}
                 - RJ002005 - The provided AVC exists at a different location: {AVC}
                 - RJ002006 - The provided AVC has recently been disconnected at a different location: {AVC}
     """

    id: str
    external_id: str | Unset = UNSET
    href: str | Unset = UNSET
    site_restriction: list[SiteRestriction] | Unset = UNSET
    termination_error: NbnSiteRestrictionError | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.nbn_site_restriction_error import NbnSiteRestrictionError # noqa: PLC0415
        from ..models.site_restriction import SiteRestriction # noqa: PLC0415
        id = self.id

        external_id = self.external_id

        href = self.href

        site_restriction: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.site_restriction, Unset):
            site_restriction = []
            for site_restriction_item_data in self.site_restriction:
                site_restriction_item = site_restriction_item_data.to_dict()
                site_restriction.append(site_restriction_item)



        termination_error: dict[str, Any] | Unset = UNSET
        if not isinstance(self.termination_error, Unset):
            termination_error = self.termination_error.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
        })
        if external_id is not UNSET:
            field_dict["externalId"] = external_id
        if href is not UNSET:
            field_dict["href"] = href
        if site_restriction is not UNSET:
            field_dict["siteRestriction"] = site_restriction
        if termination_error is not UNSET:
            field_dict["terminationError"] = termination_error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.nbn_site_restriction_error import NbnSiteRestrictionError # noqa: PLC0415
        from ..models.site_restriction import SiteRestriction # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        external_id = d.pop("externalId", UNSET)

        href = d.pop("href", UNSET)

        _site_restriction = d.pop("siteRestriction", UNSET)
        site_restriction: list[SiteRestriction] | Unset = UNSET
        if _site_restriction is not UNSET:
            site_restriction = []
            for site_restriction_item_data in _site_restriction:
                site_restriction_item = SiteRestriction.from_dict(site_restriction_item_data)



                site_restriction.append(site_restriction_item)


        _termination_error = d.pop("terminationError", UNSET)
        termination_error: NbnSiteRestrictionError | Unset
        if isinstance(_termination_error,  Unset):
            termination_error = UNSET
        else:
            termination_error = NbnSiteRestrictionError.from_dict(_termination_error)




        service_qualification = cls(
            id=id,
            external_id=external_id,
            href=href,
            site_restriction=site_restriction,
            termination_error=termination_error,
        )


        service_qualification.additional_properties = d
        return service_qualification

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
