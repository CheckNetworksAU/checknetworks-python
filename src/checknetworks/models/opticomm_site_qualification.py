from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.opticomm_site_restriction import OpticommSiteRestriction





T = TypeVar("T", bound="OpticommSiteQualification")



@_attrs_define
class OpticommSiteQualification:
    """ The carrier's own npis-service-qualification `SiteQualification` document. An integration built against Opticomm
    reads it unchanged. We serve it from our qualification cache, which is fresh until 01:00 Sydney the next day. A
    request carrying `customerAuthorityDate` is always answered live. `href` points at this API's own resources.

        Attributes:
            id (str | Unset): The qualified Opticomm Property ID (OPC #). Example: OPC000000016441.
            href (str | Unset): This qualification on this API. Example:
                https://api.checknetworks.com/opticomm/singleSiteQualification/OPC000000016441.
            site_restriction (OpticommSiteRestriction | Unset): The qualification body. It holds the property's
                serviceability, features, charges, boundaries, NTD/port inventory and technology, exactly as the carrier answers
                them. We omit upstream resource links that do not resolve here. They are `supportingProduct[].href`,
                `supportingResource[].href` and product catalog hrefs. `siteRestriction.href` points at this API's own address
                resource.
            base_type (str | Unset):
            schema_location (str | Unset):
     """

    id: str | Unset = UNSET
    href: str | Unset = UNSET
    site_restriction: OpticommSiteRestriction | Unset = UNSET
    base_type: str | Unset = UNSET
    schema_location: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.opticomm_site_restriction import OpticommSiteRestriction # noqa: PLC0415
        id = self.id

        href = self.href

        site_restriction: dict[str, Any] | Unset = UNSET
        if not isinstance(self.site_restriction, Unset):
            site_restriction = self.site_restriction.to_dict()

        base_type = self.base_type

        schema_location = self.schema_location


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if href is not UNSET:
            field_dict["href"] = href
        if site_restriction is not UNSET:
            field_dict["siteRestriction"] = site_restriction
        if base_type is not UNSET:
            field_dict["@baseType"] = base_type
        if schema_location is not UNSET:
            field_dict["@schemaLocation"] = schema_location

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.opticomm_site_restriction import OpticommSiteRestriction # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        href = d.pop("href", UNSET)

        _site_restriction = d.pop("siteRestriction", UNSET)
        site_restriction: OpticommSiteRestriction | Unset
        if isinstance(_site_restriction,  Unset):
            site_restriction = UNSET
        else:
            site_restriction = OpticommSiteRestriction.from_dict(_site_restriction)




        base_type = d.pop("@baseType", UNSET)

        schema_location = d.pop("@schemaLocation", UNSET)

        opticomm_site_qualification = cls(
            id=id,
            href=href,
            site_restriction=site_restriction,
            base_type=base_type,
            schema_location=schema_location,
        )


        opticomm_site_qualification.additional_properties = d
        return opticomm_site_qualification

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
