from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.opticomm_site_restriction_supporting_product_features import OpticommSiteRestrictionSupportingProductFeatures
  from ..models.opticomm_site_restriction_supporting_product_item import OpticommSiteRestrictionSupportingProductItem
  from ..models.opticomm_site_restriction_supporting_related_location_features import OpticommSiteRestrictionSupportingRelatedLocationFeatures
  from ..models.opticomm_site_restriction_supporting_related_site_boundaries import OpticommSiteRestrictionSupportingRelatedSiteBoundaries
  from ..models.opticomm_site_restriction_supporting_resource_item import OpticommSiteRestrictionSupportingResourceItem
  from ..models.opticomm_site_restriction_supporting_technology import OpticommSiteRestrictionSupportingTechnology





T = TypeVar("T", bound="OpticommSiteRestriction")



@_attrs_define
class OpticommSiteRestriction:
    """ The qualification body. It holds the property's serviceability, features, charges, boundaries, NTD/port inventory
    and technology, exactly as the carrier answers them. We omit upstream resource links that do not resolve here. They
    are `supportingProduct[].href`, `supportingResource[].href` and product catalog hrefs. `siteRestriction.href` points
    at this API's own address resource.

        Attributes:
            href (str | Unset): The qualified property on this API. Example:
                https://api.checknetworks.com/opticomm/geographicAddress/OPC000000016441.
            id (str | Unset):  Example: OPC000000016441.
            name (str | Unset): The property's display address. Example: 16 Lochiel Parkway, Campbelltown, SA 5074.
            role (str | Unset):
            customer_authority_date (datetime.date | Unset): Echoed on a transfer qualification.
            serviceability_status (str | Unset): Serviceable / Rejected, as upstream enumerates it. Example: Serviceable.
            supporting_product (list[OpticommSiteRestrictionSupportingProductItem] | Unset): Product instances already at
                the property. `serviceProviderId` names the RSP the end user deals with today, and we keep it. We omit the
                upstream `href`, which does not resolve here.
            supporting_product_features (OpticommSiteRestrictionSupportingProductFeatures | Unset): Feature availability at
                the property, as one object. The carrier's swagger declares an array, but the live carrier sends one object, and
                this API relays what the carrier sends. `productAvailability` is present only when you ask for it with
                `?productAvailability=true`.
            supporting_related_location_features (OpticommSiteRestrictionSupportingRelatedLocationFeatures | Unset):
                Charges, activity flags and demand/transfer availability.
            supporting_related_site_boundaries (OpticommSiteRestrictionSupportingRelatedSiteBoundaries | Unset):
            supporting_resource (list[OpticommSiteRestrictionSupportingResourceItem] | Unset): The NTD (OTD) inventory. It
                covers the device, bandwidth and UNI ports.
            supporting_technology (OpticommSiteRestrictionSupportingTechnology | Unset):
            base_type (str | Unset):
            schema_location (str | Unset):
            type_ (str | Unset):
     """

    href: str | Unset = UNSET
    id: str | Unset = UNSET
    name: str | Unset = UNSET
    role: str | Unset = UNSET
    customer_authority_date: datetime.date | Unset = UNSET
    serviceability_status: str | Unset = UNSET
    supporting_product: list[OpticommSiteRestrictionSupportingProductItem] | Unset = UNSET
    supporting_product_features: OpticommSiteRestrictionSupportingProductFeatures | Unset = UNSET
    supporting_related_location_features: OpticommSiteRestrictionSupportingRelatedLocationFeatures | Unset = UNSET
    supporting_related_site_boundaries: OpticommSiteRestrictionSupportingRelatedSiteBoundaries | Unset = UNSET
    supporting_resource: list[OpticommSiteRestrictionSupportingResourceItem] | Unset = UNSET
    supporting_technology: OpticommSiteRestrictionSupportingTechnology | Unset = UNSET
    base_type: str | Unset = UNSET
    schema_location: str | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.opticomm_site_restriction_supporting_product_features import OpticommSiteRestrictionSupportingProductFeatures # noqa: PLC0415
        from ..models.opticomm_site_restriction_supporting_product_item import OpticommSiteRestrictionSupportingProductItem # noqa: PLC0415
        from ..models.opticomm_site_restriction_supporting_related_location_features import OpticommSiteRestrictionSupportingRelatedLocationFeatures # noqa: PLC0415
        from ..models.opticomm_site_restriction_supporting_related_site_boundaries import OpticommSiteRestrictionSupportingRelatedSiteBoundaries # noqa: PLC0415
        from ..models.opticomm_site_restriction_supporting_resource_item import OpticommSiteRestrictionSupportingResourceItem # noqa: PLC0415
        from ..models.opticomm_site_restriction_supporting_technology import OpticommSiteRestrictionSupportingTechnology # noqa: PLC0415
        href = self.href

        id = self.id

        name = self.name

        role = self.role

        customer_authority_date: str | Unset = UNSET
        if not isinstance(self.customer_authority_date, Unset):
            customer_authority_date = self.customer_authority_date.isoformat()

        serviceability_status = self.serviceability_status

        supporting_product: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.supporting_product, Unset):
            supporting_product = []
            for supporting_product_item_data in self.supporting_product:
                supporting_product_item = supporting_product_item_data.to_dict()
                supporting_product.append(supporting_product_item)



        supporting_product_features: dict[str, Any] | Unset = UNSET
        if not isinstance(self.supporting_product_features, Unset):
            supporting_product_features = self.supporting_product_features.to_dict()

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

        base_type = self.base_type

        schema_location = self.schema_location

        type_ = self.type_


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if href is not UNSET:
            field_dict["href"] = href
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if role is not UNSET:
            field_dict["role"] = role
        if customer_authority_date is not UNSET:
            field_dict["customerAuthorityDate"] = customer_authority_date
        if serviceability_status is not UNSET:
            field_dict["serviceabilityStatus"] = serviceability_status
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
        if base_type is not UNSET:
            field_dict["@baseType"] = base_type
        if schema_location is not UNSET:
            field_dict["@schemaLocation"] = schema_location
        if type_ is not UNSET:
            field_dict["@type"] = type_

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.opticomm_site_restriction_supporting_product_features import OpticommSiteRestrictionSupportingProductFeatures # noqa: PLC0415
        from ..models.opticomm_site_restriction_supporting_product_item import OpticommSiteRestrictionSupportingProductItem # noqa: PLC0415
        from ..models.opticomm_site_restriction_supporting_related_location_features import OpticommSiteRestrictionSupportingRelatedLocationFeatures # noqa: PLC0415
        from ..models.opticomm_site_restriction_supporting_related_site_boundaries import OpticommSiteRestrictionSupportingRelatedSiteBoundaries # noqa: PLC0415
        from ..models.opticomm_site_restriction_supporting_resource_item import OpticommSiteRestrictionSupportingResourceItem # noqa: PLC0415
        from ..models.opticomm_site_restriction_supporting_technology import OpticommSiteRestrictionSupportingTechnology # noqa: PLC0415
        d = dict(src_dict)
        href = d.pop("href", UNSET)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        role = d.pop("role", UNSET)

        _customer_authority_date = d.pop("customerAuthorityDate", UNSET)
        customer_authority_date: datetime.date | Unset
        if isinstance(_customer_authority_date,  Unset):
            customer_authority_date = UNSET
        else:
            customer_authority_date = datetime.date.fromisoformat(_customer_authority_date)




        serviceability_status = d.pop("serviceabilityStatus", UNSET)

        _supporting_product = d.pop("supportingProduct", UNSET)
        supporting_product: list[OpticommSiteRestrictionSupportingProductItem] | Unset = UNSET
        if _supporting_product is not UNSET:
            supporting_product = []
            for supporting_product_item_data in _supporting_product:
                supporting_product_item = OpticommSiteRestrictionSupportingProductItem.from_dict(supporting_product_item_data)



                supporting_product.append(supporting_product_item)


        _supporting_product_features = d.pop("supportingProductFeatures", UNSET)
        supporting_product_features: OpticommSiteRestrictionSupportingProductFeatures | Unset
        if isinstance(_supporting_product_features,  Unset):
            supporting_product_features = UNSET
        else:
            supporting_product_features = OpticommSiteRestrictionSupportingProductFeatures.from_dict(_supporting_product_features)




        _supporting_related_location_features = d.pop("supportingRelatedLocationFeatures", UNSET)
        supporting_related_location_features: OpticommSiteRestrictionSupportingRelatedLocationFeatures | Unset
        if isinstance(_supporting_related_location_features,  Unset):
            supporting_related_location_features = UNSET
        else:
            supporting_related_location_features = OpticommSiteRestrictionSupportingRelatedLocationFeatures.from_dict(_supporting_related_location_features)




        _supporting_related_site_boundaries = d.pop("supportingRelatedSiteBoundaries", UNSET)
        supporting_related_site_boundaries: OpticommSiteRestrictionSupportingRelatedSiteBoundaries | Unset
        if isinstance(_supporting_related_site_boundaries,  Unset):
            supporting_related_site_boundaries = UNSET
        else:
            supporting_related_site_boundaries = OpticommSiteRestrictionSupportingRelatedSiteBoundaries.from_dict(_supporting_related_site_boundaries)




        _supporting_resource = d.pop("supportingResource", UNSET)
        supporting_resource: list[OpticommSiteRestrictionSupportingResourceItem] | Unset = UNSET
        if _supporting_resource is not UNSET:
            supporting_resource = []
            for supporting_resource_item_data in _supporting_resource:
                supporting_resource_item = OpticommSiteRestrictionSupportingResourceItem.from_dict(supporting_resource_item_data)



                supporting_resource.append(supporting_resource_item)


        _supporting_technology = d.pop("supportingTechnology", UNSET)
        supporting_technology: OpticommSiteRestrictionSupportingTechnology | Unset
        if isinstance(_supporting_technology,  Unset):
            supporting_technology = UNSET
        else:
            supporting_technology = OpticommSiteRestrictionSupportingTechnology.from_dict(_supporting_technology)




        base_type = d.pop("@baseType", UNSET)

        schema_location = d.pop("@schemaLocation", UNSET)

        type_ = d.pop("@type", UNSET)

        opticomm_site_restriction = cls(
            href=href,
            id=id,
            name=name,
            role=role,
            customer_authority_date=customer_authority_date,
            serviceability_status=serviceability_status,
            supporting_product=supporting_product,
            supporting_product_features=supporting_product_features,
            supporting_related_location_features=supporting_related_location_features,
            supporting_related_site_boundaries=supporting_related_site_boundaries,
            supporting_resource=supporting_resource,
            supporting_technology=supporting_technology,
            base_type=base_type,
            schema_location=schema_location,
            type_=type_,
        )


        opticomm_site_restriction.additional_properties = d
        return opticomm_site_restriction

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
