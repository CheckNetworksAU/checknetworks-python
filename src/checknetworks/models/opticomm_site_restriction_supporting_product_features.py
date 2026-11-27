from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.opticomm_site_restriction_supporting_product_features_bandwidth_rates_supported_item import OpticommSiteRestrictionSupportingProductFeaturesBandwidthRatesSupportedItem
  from ..models.opticomm_site_restriction_supporting_product_features_capacity_availability_item import OpticommSiteRestrictionSupportingProductFeaturesCapacityAvailabilityItem
  from ..models.opticomm_site_restriction_supporting_product_features_product_availability_item import OpticommSiteRestrictionSupportingProductFeaturesProductAvailabilityItem





T = TypeVar("T", bound="OpticommSiteRestrictionSupportingProductFeatures")



@_attrs_define
class OpticommSiteRestrictionSupportingProductFeatures:
    """ Feature availability at the property, as one object: the carrier's swagger declares an array, but the live carrier
    sends one object, and this API relays what the carrier sends. `productAvailability` is present only when the request
    asked for it (`?productAvailability=true`).

        Attributes:
            ftpuniv (bool | Unset):
            i_po_e (bool | Unset):
            i_pv_6 (bool | Unset):
            i_pv_6i_po_e (bool | Unset):
            tc1 (bool | Unset):
            tc2 (bool | Unset):
            mtu (float | Unset):
            qin_q (bool | Unset):
            type_ (str | Unset):
            version (str | Unset):
            capacity_availability (list[OpticommSiteRestrictionSupportingProductFeaturesCapacityAvailabilityItem] | Unset):
            product_availability (list[OpticommSiteRestrictionSupportingProductFeaturesProductAvailabilityItem] | Unset):
                The bandwidth products orderable at the property, by Opticomm's product code.
            bandwidth_rates_supported (list[OpticommSiteRestrictionSupportingProductFeaturesBandwidthRatesSupportedItem] |
                Unset):
            base_type (str | Unset):
            schema_location (str | Unset):
     """

    ftpuniv: bool | Unset = UNSET
    i_po_e: bool | Unset = UNSET
    i_pv_6: bool | Unset = UNSET
    i_pv_6i_po_e: bool | Unset = UNSET
    tc1: bool | Unset = UNSET
    tc2: bool | Unset = UNSET
    mtu: float | Unset = UNSET
    qin_q: bool | Unset = UNSET
    type_: str | Unset = UNSET
    version: str | Unset = UNSET
    capacity_availability: list[OpticommSiteRestrictionSupportingProductFeaturesCapacityAvailabilityItem] | Unset = UNSET
    product_availability: list[OpticommSiteRestrictionSupportingProductFeaturesProductAvailabilityItem] | Unset = UNSET
    bandwidth_rates_supported: list[OpticommSiteRestrictionSupportingProductFeaturesBandwidthRatesSupportedItem] | Unset = UNSET
    base_type: str | Unset = UNSET
    schema_location: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.opticomm_site_restriction_supporting_product_features_bandwidth_rates_supported_item import OpticommSiteRestrictionSupportingProductFeaturesBandwidthRatesSupportedItem # noqa: PLC0415
        from ..models.opticomm_site_restriction_supporting_product_features_capacity_availability_item import OpticommSiteRestrictionSupportingProductFeaturesCapacityAvailabilityItem # noqa: PLC0415
        from ..models.opticomm_site_restriction_supporting_product_features_product_availability_item import OpticommSiteRestrictionSupportingProductFeaturesProductAvailabilityItem # noqa: PLC0415
        ftpuniv = self.ftpuniv

        i_po_e = self.i_po_e

        i_pv_6 = self.i_pv_6

        i_pv_6i_po_e = self.i_pv_6i_po_e

        tc1 = self.tc1

        tc2 = self.tc2

        mtu = self.mtu

        qin_q = self.qin_q

        type_ = self.type_

        version = self.version

        capacity_availability: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.capacity_availability, Unset):
            capacity_availability = []
            for capacity_availability_item_data in self.capacity_availability:
                capacity_availability_item = capacity_availability_item_data.to_dict()
                capacity_availability.append(capacity_availability_item)



        product_availability: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.product_availability, Unset):
            product_availability = []
            for product_availability_item_data in self.product_availability:
                product_availability_item = product_availability_item_data.to_dict()
                product_availability.append(product_availability_item)



        bandwidth_rates_supported: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.bandwidth_rates_supported, Unset):
            bandwidth_rates_supported = []
            for bandwidth_rates_supported_item_data in self.bandwidth_rates_supported:
                bandwidth_rates_supported_item = bandwidth_rates_supported_item_data.to_dict()
                bandwidth_rates_supported.append(bandwidth_rates_supported_item)



        base_type = self.base_type

        schema_location = self.schema_location


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if ftpuniv is not UNSET:
            field_dict["FTPUNIV"] = ftpuniv
        if i_po_e is not UNSET:
            field_dict["IPoE"] = i_po_e
        if i_pv_6 is not UNSET:
            field_dict["IPv6"] = i_pv_6
        if i_pv_6i_po_e is not UNSET:
            field_dict["IPv6IPoE"] = i_pv_6i_po_e
        if tc1 is not UNSET:
            field_dict["TC1"] = tc1
        if tc2 is not UNSET:
            field_dict["TC2"] = tc2
        if mtu is not UNSET:
            field_dict["MTU"] = mtu
        if qin_q is not UNSET:
            field_dict["QinQ"] = qin_q
        if type_ is not UNSET:
            field_dict["type"] = type_
        if version is not UNSET:
            field_dict["version"] = version
        if capacity_availability is not UNSET:
            field_dict["capacityAvailability"] = capacity_availability
        if product_availability is not UNSET:
            field_dict["productAvailability"] = product_availability
        if bandwidth_rates_supported is not UNSET:
            field_dict["bandwidthRatesSupported"] = bandwidth_rates_supported
        if base_type is not UNSET:
            field_dict["@baseType"] = base_type
        if schema_location is not UNSET:
            field_dict["@schemaLocation"] = schema_location

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.opticomm_site_restriction_supporting_product_features_bandwidth_rates_supported_item import OpticommSiteRestrictionSupportingProductFeaturesBandwidthRatesSupportedItem # noqa: PLC0415
        from ..models.opticomm_site_restriction_supporting_product_features_capacity_availability_item import OpticommSiteRestrictionSupportingProductFeaturesCapacityAvailabilityItem # noqa: PLC0415
        from ..models.opticomm_site_restriction_supporting_product_features_product_availability_item import OpticommSiteRestrictionSupportingProductFeaturesProductAvailabilityItem # noqa: PLC0415
        d = dict(src_dict)
        ftpuniv = d.pop("FTPUNIV", UNSET)

        i_po_e = d.pop("IPoE", UNSET)

        i_pv_6 = d.pop("IPv6", UNSET)

        i_pv_6i_po_e = d.pop("IPv6IPoE", UNSET)

        tc1 = d.pop("TC1", UNSET)

        tc2 = d.pop("TC2", UNSET)

        mtu = d.pop("MTU", UNSET)

        qin_q = d.pop("QinQ", UNSET)

        type_ = d.pop("type", UNSET)

        version = d.pop("version", UNSET)

        _capacity_availability = d.pop("capacityAvailability", UNSET)
        capacity_availability: list[OpticommSiteRestrictionSupportingProductFeaturesCapacityAvailabilityItem] | Unset = UNSET
        if _capacity_availability is not UNSET:
            capacity_availability = []
            for capacity_availability_item_data in _capacity_availability:
                capacity_availability_item = OpticommSiteRestrictionSupportingProductFeaturesCapacityAvailabilityItem.from_dict(capacity_availability_item_data)



                capacity_availability.append(capacity_availability_item)


        _product_availability = d.pop("productAvailability", UNSET)
        product_availability: list[OpticommSiteRestrictionSupportingProductFeaturesProductAvailabilityItem] | Unset = UNSET
        if _product_availability is not UNSET:
            product_availability = []
            for product_availability_item_data in _product_availability:
                product_availability_item = OpticommSiteRestrictionSupportingProductFeaturesProductAvailabilityItem.from_dict(product_availability_item_data)



                product_availability.append(product_availability_item)


        _bandwidth_rates_supported = d.pop("bandwidthRatesSupported", UNSET)
        bandwidth_rates_supported: list[OpticommSiteRestrictionSupportingProductFeaturesBandwidthRatesSupportedItem] | Unset = UNSET
        if _bandwidth_rates_supported is not UNSET:
            bandwidth_rates_supported = []
            for bandwidth_rates_supported_item_data in _bandwidth_rates_supported:
                bandwidth_rates_supported_item = OpticommSiteRestrictionSupportingProductFeaturesBandwidthRatesSupportedItem.from_dict(bandwidth_rates_supported_item_data)



                bandwidth_rates_supported.append(bandwidth_rates_supported_item)


        base_type = d.pop("@baseType", UNSET)

        schema_location = d.pop("@schemaLocation", UNSET)

        opticomm_site_restriction_supporting_product_features = cls(
            ftpuniv=ftpuniv,
            i_po_e=i_po_e,
            i_pv_6=i_pv_6,
            i_pv_6i_po_e=i_pv_6i_po_e,
            tc1=tc1,
            tc2=tc2,
            mtu=mtu,
            qin_q=qin_q,
            type_=type_,
            version=version,
            capacity_availability=capacity_availability,
            product_availability=product_availability,
            bandwidth_rates_supported=bandwidth_rates_supported,
            base_type=base_type,
            schema_location=schema_location,
        )


        opticomm_site_restriction_supporting_product_features.additional_properties = d
        return opticomm_site_restriction_supporting_product_features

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
