from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.site_restriction_serviceability_status import check_site_restriction_serviceability_status
from ..models.site_restriction_serviceability_status import SiteRestrictionServiceabilityStatus
from ..models.site_restriction_status import check_site_restriction_status
from ..models.site_restriction_status import SiteRestrictionStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.nbn_site_restriction_error import NbnSiteRestrictionError
  from ..models.nbn_site_restriction_note import NbnSiteRestrictionNote
  from ..models.supporting_product_features import SupportingProductFeatures
  from ..models.supporting_product_reference import SupportingProductReference
  from ..models.supporting_related_location_features import SupportingRelatedLocationFeatures
  from ..models.supporting_related_site_boundaries import SupportingRelatedSiteBoundaries
  from ..models.supporting_resource import SupportingResource
  from ..models.supporting_technology import SupportingTechnology





T = TypeVar("T", bound="SiteRestriction")



@_attrs_define
class SiteRestriction:
    """ One location's qualification, in nbn's own shape as Kinetix returns it. `supportingProduct` is present only when the
    request carried `customerAuthorityDate`, and `serviceIDMatch` only when it carried `serviceRef`.

        Attributes:
            id (str | Unset): A string. Unique identifier of a place - Must be a geographicAddress ID or GeographicLocation
                ID or GeographicSite ID.
            href (str | Unset): Link to this location's address, `/nbn/address/{locId}`, on this API.
            name (str | Unset): A string. Short text describing the place
            base_type (str | Unset):
            customer_authority_date (str | Unset): The value inserted will be a DateTime stamp in UTC format "yyyy-MM-
                ddThh:mm:ssZ" and the type field will be empty. It must be less than 45 calendar days old.
            serviceability_status (SiteRestrictionServiceabilityStatus | Unset): The resulting serviceability status, per
                location for NEBS access technologies. Example: Rejected.
            status (SiteRestrictionStatus | Unset): Status of Enterprise Ethernet (EE) product serviceability. "Valid":
                Location is serviceable for EEAS now. "Product Unavailable": Location is not serviceable for EEAS. May contain a
                subsequent estimatedAvailabilityDate attribute. Example: Valid.
            site_restriction_error (NbnSiteRestrictionError | Unset): nbn's refusal of a qualification item, as nbn sends
                it. On a Service Transfer check, the reason the `serviceRef` did not validate:

                 - RJ002003 - The provided AVC does not exist: {AVC}
                 - RJ002004 - The provided AVC has recently been disconnected: {AVC}
                 - RJ002005 - The provided AVC exists at a different location: {AVC}
                 - RJ002006 - The provided AVC has recently been disconnected at a different location: {AVC}
            notes (list[NbnSiteRestrictionNote] | Unset): nbn's notes on the qualification, such as an NTD that may need
                optimising.
            supporting_product (list[SupportingProductReference] | Unset): The services already at the location. Returned
                only when the request carried `customerAuthorityDate`.
            supporting_product_features (list[SupportingProductFeatures] | Unset):
            supporting_related_location_features (SupportingRelatedLocationFeatures | Unset):
            supporting_related_site_boundaries (SupportingRelatedSiteBoundaries | Unset):
            supporting_resource (list[SupportingResource] | Unset):
            supporting_technology (SupportingTechnology | Unset):
     """

    id: str | Unset = UNSET
    href: str | Unset = UNSET
    name: str | Unset = UNSET
    base_type: str | Unset = UNSET
    customer_authority_date: str | Unset = UNSET
    serviceability_status: SiteRestrictionServiceabilityStatus | Unset = UNSET
    status: SiteRestrictionStatus | Unset = UNSET
    site_restriction_error: NbnSiteRestrictionError | Unset = UNSET
    notes: list[NbnSiteRestrictionNote] | Unset = UNSET
    supporting_product: list[SupportingProductReference] | Unset = UNSET
    supporting_product_features: list[SupportingProductFeatures] | Unset = UNSET
    supporting_related_location_features: SupportingRelatedLocationFeatures | Unset = UNSET
    supporting_related_site_boundaries: SupportingRelatedSiteBoundaries | Unset = UNSET
    supporting_resource: list[SupportingResource] | Unset = UNSET
    supporting_technology: SupportingTechnology | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.nbn_site_restriction_error import NbnSiteRestrictionError # noqa: PLC0415
        from ..models.nbn_site_restriction_note import NbnSiteRestrictionNote # noqa: PLC0415
        from ..models.supporting_product_features import SupportingProductFeatures # noqa: PLC0415
        from ..models.supporting_product_reference import SupportingProductReference # noqa: PLC0415
        from ..models.supporting_related_location_features import SupportingRelatedLocationFeatures # noqa: PLC0415
        from ..models.supporting_related_site_boundaries import SupportingRelatedSiteBoundaries # noqa: PLC0415
        from ..models.supporting_resource import SupportingResource # noqa: PLC0415
        from ..models.supporting_technology import SupportingTechnology # noqa: PLC0415
        id = self.id

        href = self.href

        name = self.name

        base_type = self.base_type

        customer_authority_date = self.customer_authority_date

        serviceability_status: str | Unset = UNSET
        if not isinstance(self.serviceability_status, Unset):
            serviceability_status = self.serviceability_status


        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        site_restriction_error: dict[str, Any] | Unset = UNSET
        if not isinstance(self.site_restriction_error, Unset):
            site_restriction_error = self.site_restriction_error.to_dict()

        notes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.notes, Unset):
            notes = []
            for notes_item_data in self.notes:
                notes_item = notes_item_data.to_dict()
                notes.append(notes_item)



        supporting_product: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.supporting_product, Unset):
            supporting_product = []
            for supporting_product_item_data in self.supporting_product:
                supporting_product_item = supporting_product_item_data.to_dict()
                supporting_product.append(supporting_product_item)



        supporting_product_features: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.supporting_product_features, Unset):
            supporting_product_features = []
            for supporting_product_features_item_data in self.supporting_product_features:
                supporting_product_features_item = supporting_product_features_item_data.to_dict()
                supporting_product_features.append(supporting_product_features_item)



        supporting_related_location_features: dict[str, Any] | Unset = UNSET
        if not isinstance(self.supporting_related_location_features, Unset):
            supporting_related_location_features = self.supporting_related_location_features.to_dict()

        supporting_related_site_boundaries: dict[str, Any] | Unset = UNSET
        if not isinstance(self.supporting_related_site_boundaries, Unset):
            supporting_related_site_boundaries = self.supporting_related_site_boundaries.to_dict()

        supporting_resource: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.supporting_resource, Unset):
            supporting_resource = []
            for supporting_resource_item_data in self.supporting_resource:
                supporting_resource_item = supporting_resource_item_data.to_dict()
                supporting_resource.append(supporting_resource_item)



        supporting_technology: dict[str, Any] | Unset = UNSET
        if not isinstance(self.supporting_technology, Unset):
            supporting_technology = self.supporting_technology.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if href is not UNSET:
            field_dict["href"] = href
        if name is not UNSET:
            field_dict["name"] = name
        if base_type is not UNSET:
            field_dict["@baseType"] = base_type
        if customer_authority_date is not UNSET:
            field_dict["customerAuthorityDate"] = customer_authority_date
        if serviceability_status is not UNSET:
            field_dict["serviceabilityStatus"] = serviceability_status
        if status is not UNSET:
            field_dict["status"] = status
        if site_restriction_error is not UNSET:
            field_dict["siteRestrictionError"] = site_restriction_error
        if notes is not UNSET:
            field_dict["notes"] = notes
        if supporting_product is not UNSET:
            field_dict["supportingProduct"] = supporting_product
        if supporting_product_features is not UNSET:
            field_dict["supportingProductFeatures"] = supporting_product_features
        if supporting_related_location_features is not UNSET:
            field_dict["supportingRelatedLocationFeatures"] = supporting_related_location_features
        if supporting_related_site_boundaries is not UNSET:
            field_dict["supportingRelatedSiteBoundaries"] = supporting_related_site_boundaries
        if supporting_resource is not UNSET:
            field_dict["supportingResource"] = supporting_resource
        if supporting_technology is not UNSET:
            field_dict["supportingTechnology"] = supporting_technology

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.nbn_site_restriction_error import NbnSiteRestrictionError # noqa: PLC0415
        from ..models.nbn_site_restriction_note import NbnSiteRestrictionNote # noqa: PLC0415
        from ..models.supporting_product_features import SupportingProductFeatures # noqa: PLC0415
        from ..models.supporting_product_reference import SupportingProductReference # noqa: PLC0415
        from ..models.supporting_related_location_features import SupportingRelatedLocationFeatures # noqa: PLC0415
        from ..models.supporting_related_site_boundaries import SupportingRelatedSiteBoundaries # noqa: PLC0415
        from ..models.supporting_resource import SupportingResource # noqa: PLC0415
        from ..models.supporting_technology import SupportingTechnology # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        href = d.pop("href", UNSET)

        name = d.pop("name", UNSET)

        base_type = d.pop("@baseType", UNSET)

        customer_authority_date = d.pop("customerAuthorityDate", UNSET)

        _serviceability_status = d.pop("serviceabilityStatus", UNSET)
        serviceability_status: SiteRestrictionServiceabilityStatus | Unset
        if isinstance(_serviceability_status,  Unset):
            serviceability_status = UNSET
        else:
            serviceability_status = check_site_restriction_serviceability_status(_serviceability_status)




        _status = d.pop("status", UNSET)
        status: SiteRestrictionStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_site_restriction_status(_status)




        _site_restriction_error = d.pop("siteRestrictionError", UNSET)
        site_restriction_error: NbnSiteRestrictionError | Unset
        if isinstance(_site_restriction_error,  Unset):
            site_restriction_error = UNSET
        else:
            site_restriction_error = NbnSiteRestrictionError.from_dict(_site_restriction_error)




        _notes = d.pop("notes", UNSET)
        notes: list[NbnSiteRestrictionNote] | Unset = UNSET
        if _notes is not UNSET:
            notes = []
            for notes_item_data in _notes:
                notes_item = NbnSiteRestrictionNote.from_dict(notes_item_data)



                notes.append(notes_item)


        _supporting_product = d.pop("supportingProduct", UNSET)
        supporting_product: list[SupportingProductReference] | Unset = UNSET
        if _supporting_product is not UNSET:
            supporting_product = []
            for supporting_product_item_data in _supporting_product:
                supporting_product_item = SupportingProductReference.from_dict(supporting_product_item_data)



                supporting_product.append(supporting_product_item)


        _supporting_product_features = d.pop("supportingProductFeatures", UNSET)
        supporting_product_features: list[SupportingProductFeatures] | Unset = UNSET
        if _supporting_product_features is not UNSET:
            supporting_product_features = []
            for supporting_product_features_item_data in _supporting_product_features:
                supporting_product_features_item = SupportingProductFeatures.from_dict(supporting_product_features_item_data)



                supporting_product_features.append(supporting_product_features_item)


        _supporting_related_location_features = d.pop("supportingRelatedLocationFeatures", UNSET)
        supporting_related_location_features: SupportingRelatedLocationFeatures | Unset
        if isinstance(_supporting_related_location_features,  Unset):
            supporting_related_location_features = UNSET
        else:
            supporting_related_location_features = SupportingRelatedLocationFeatures.from_dict(_supporting_related_location_features)




        _supporting_related_site_boundaries = d.pop("supportingRelatedSiteBoundaries", UNSET)
        supporting_related_site_boundaries: SupportingRelatedSiteBoundaries | Unset
        if isinstance(_supporting_related_site_boundaries,  Unset):
            supporting_related_site_boundaries = UNSET
        else:
            supporting_related_site_boundaries = SupportingRelatedSiteBoundaries.from_dict(_supporting_related_site_boundaries)




        _supporting_resource = d.pop("supportingResource", UNSET)
        supporting_resource: list[SupportingResource] | Unset = UNSET
        if _supporting_resource is not UNSET:
            supporting_resource = []
            for supporting_resource_item_data in _supporting_resource:
                supporting_resource_item = SupportingResource.from_dict(supporting_resource_item_data)



                supporting_resource.append(supporting_resource_item)


        _supporting_technology = d.pop("supportingTechnology", UNSET)
        supporting_technology: SupportingTechnology | Unset
        if isinstance(_supporting_technology,  Unset):
            supporting_technology = UNSET
        else:
            supporting_technology = SupportingTechnology.from_dict(_supporting_technology)




        site_restriction = cls(
            id=id,
            href=href,
            name=name,
            base_type=base_type,
            customer_authority_date=customer_authority_date,
            serviceability_status=serviceability_status,
            status=status,
            site_restriction_error=site_restriction_error,
            notes=notes,
            supporting_product=supporting_product,
            supporting_product_features=supporting_product_features,
            supporting_related_location_features=supporting_related_location_features,
            supporting_related_site_boundaries=supporting_related_site_boundaries,
            supporting_resource=supporting_resource,
            supporting_technology=supporting_technology,
        )


        site_restriction.additional_properties = d
        return site_restriction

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
