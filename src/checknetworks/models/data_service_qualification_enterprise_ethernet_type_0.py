from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="DataServiceQualificationEnterpriseEthernetType0")



@_attrs_define
class DataServiceQualificationEnterpriseEthernetType0:
    """ The NBN Enterprise Ethernet check at the premises. Null when we cannot resolve an NBN footprint or the check was
    unavailable.

        Attributes:
            available (bool | Unset):
            status (str | Unset):  Example: Valid.
            region (None | str | Unset):
            zone (None | str | Unset):
            poi (None | str | Unset):
            build_category (None | str | Unset):
            primary_access_technology (None | str | Unset):
     """

    available: bool | Unset = UNSET
    status: str | Unset = UNSET
    region: None | str | Unset = UNSET
    zone: None | str | Unset = UNSET
    poi: None | str | Unset = UNSET
    build_category: None | str | Unset = UNSET
    primary_access_technology: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        available = self.available

        status = self.status

        region: None | str | Unset
        if isinstance(self.region, Unset):
            region = UNSET
        else:
            region = self.region

        zone: None | str | Unset
        if isinstance(self.zone, Unset):
            zone = UNSET
        else:
            zone = self.zone

        poi: None | str | Unset
        if isinstance(self.poi, Unset):
            poi = UNSET
        else:
            poi = self.poi

        build_category: None | str | Unset
        if isinstance(self.build_category, Unset):
            build_category = UNSET
        else:
            build_category = self.build_category

        primary_access_technology: None | str | Unset
        if isinstance(self.primary_access_technology, Unset):
            primary_access_technology = UNSET
        else:
            primary_access_technology = self.primary_access_technology


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if available is not UNSET:
            field_dict["available"] = available
        if status is not UNSET:
            field_dict["status"] = status
        if region is not UNSET:
            field_dict["region"] = region
        if zone is not UNSET:
            field_dict["zone"] = zone
        if poi is not UNSET:
            field_dict["poi"] = poi
        if build_category is not UNSET:
            field_dict["buildCategory"] = build_category
        if primary_access_technology is not UNSET:
            field_dict["primaryAccessTechnology"] = primary_access_technology

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        available = d.pop("available", UNSET)

        status = d.pop("status", UNSET)

        def _parse_region(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        region = _parse_region(d.pop("region", UNSET))


        def _parse_zone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        zone = _parse_zone(d.pop("zone", UNSET))


        def _parse_poi(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        poi = _parse_poi(d.pop("poi", UNSET))


        def _parse_build_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        build_category = _parse_build_category(d.pop("buildCategory", UNSET))


        def _parse_primary_access_technology(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        primary_access_technology = _parse_primary_access_technology(d.pop("primaryAccessTechnology", UNSET))


        data_service_qualification_enterprise_ethernet_type_0 = cls(
            available=available,
            status=status,
            region=region,
            zone=zone,
            poi=poi,
            build_category=build_category,
            primary_access_technology=primary_access_technology,
        )


        data_service_qualification_enterprise_ethernet_type_0.additional_properties = d
        return data_service_qualification_enterprise_ethernet_type_0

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
