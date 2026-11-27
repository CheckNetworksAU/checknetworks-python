from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="SupportingRelatedSiteBoundaries")



@_attrs_define
class SupportingRelatedSiteBoundaries:
    """ 
        Attributes:
            region (str | Unset):  Example: Major Rural.
            csa_id (str | Unset):  Example: CSA400000010428.
            on_net_availability (str | Unset):  Example: Yes.
            poi_id (str | Unset):  Example: 4IPS.
            zone (str | Unset): The Enterprise Ethernet zone, on an Enterprise Ethernet qualification. Example: Zone 1.
            route_type_zone (str | Unset): On an Enterprise Ethernet qualification.
            business_fibre_zone (bool | Unset): On an Enterprise Ethernet qualification.
            local_poi (str | Unset): On an Enterprise Ethernet qualification. Example: 4IPS - IPSWICH.
     """

    region: str | Unset = UNSET
    csa_id: str | Unset = UNSET
    on_net_availability: str | Unset = UNSET
    poi_id: str | Unset = UNSET
    zone: str | Unset = UNSET
    route_type_zone: str | Unset = UNSET
    business_fibre_zone: bool | Unset = UNSET
    local_poi: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        region = self.region

        csa_id = self.csa_id

        on_net_availability = self.on_net_availability

        poi_id = self.poi_id

        zone = self.zone

        route_type_zone = self.route_type_zone

        business_fibre_zone = self.business_fibre_zone

        local_poi = self.local_poi


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if region is not UNSET:
            field_dict["region"] = region
        if csa_id is not UNSET:
            field_dict["CSAId"] = csa_id
        if on_net_availability is not UNSET:
            field_dict["onNetAvailability"] = on_net_availability
        if poi_id is not UNSET:
            field_dict["poiId"] = poi_id
        if zone is not UNSET:
            field_dict["zone"] = zone
        if route_type_zone is not UNSET:
            field_dict["routeTypeZone"] = route_type_zone
        if business_fibre_zone is not UNSET:
            field_dict["businessFibreZone"] = business_fibre_zone
        if local_poi is not UNSET:
            field_dict["localPOI"] = local_poi

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        region = d.pop("region", UNSET)

        csa_id = d.pop("CSAId", UNSET)

        on_net_availability = d.pop("onNetAvailability", UNSET)

        poi_id = d.pop("poiId", UNSET)

        zone = d.pop("zone", UNSET)

        route_type_zone = d.pop("routeTypeZone", UNSET)

        business_fibre_zone = d.pop("businessFibreZone", UNSET)

        local_poi = d.pop("localPOI", UNSET)

        supporting_related_site_boundaries = cls(
            region=region,
            csa_id=csa_id,
            on_net_availability=on_net_availability,
            poi_id=poi_id,
            zone=zone,
            route_type_zone=route_type_zone,
            business_fibre_zone=business_fibre_zone,
            local_poi=local_poi,
        )


        supporting_related_site_boundaries.additional_properties = d
        return supporting_related_site_boundaries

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
