from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="FibreUpliftSQ")



@_attrs_define
class FibreUpliftSQ:
    """ 
        Attributes:
            serviceability_class (int | None | Unset): Serviceability Class
            service_level_region (None | str | Unset): Service Level Region
            service_type (None | str | Unset): Service Type
            technology (None | str | Unset): Technology
            poi_id (None | str | Unset): POI ID
            poi_name (None | str | Unset): POI Name
     """

    serviceability_class: int | None | Unset = UNSET
    service_level_region: None | str | Unset = UNSET
    service_type: None | str | Unset = UNSET
    technology: None | str | Unset = UNSET
    poi_id: None | str | Unset = UNSET
    poi_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        serviceability_class: int | None | Unset
        if isinstance(self.serviceability_class, Unset):
            serviceability_class = UNSET
        else:
            serviceability_class = self.serviceability_class

        service_level_region: None | str | Unset
        if isinstance(self.service_level_region, Unset):
            service_level_region = UNSET
        else:
            service_level_region = self.service_level_region

        service_type: None | str | Unset
        if isinstance(self.service_type, Unset):
            service_type = UNSET
        else:
            service_type = self.service_type

        technology: None | str | Unset
        if isinstance(self.technology, Unset):
            technology = UNSET
        else:
            technology = self.technology

        poi_id: None | str | Unset
        if isinstance(self.poi_id, Unset):
            poi_id = UNSET
        else:
            poi_id = self.poi_id

        poi_name: None | str | Unset
        if isinstance(self.poi_name, Unset):
            poi_name = UNSET
        else:
            poi_name = self.poi_name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if serviceability_class is not UNSET:
            field_dict["serviceabilityClass"] = serviceability_class
        if service_level_region is not UNSET:
            field_dict["serviceLevelRegion"] = service_level_region
        if service_type is not UNSET:
            field_dict["serviceType"] = service_type
        if technology is not UNSET:
            field_dict["technology"] = technology
        if poi_id is not UNSET:
            field_dict["poiId"] = poi_id
        if poi_name is not UNSET:
            field_dict["poiName"] = poi_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_serviceability_class(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        serviceability_class = _parse_serviceability_class(d.pop("serviceabilityClass", UNSET))


        def _parse_service_level_region(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_level_region = _parse_service_level_region(d.pop("serviceLevelRegion", UNSET))


        def _parse_service_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_type = _parse_service_type(d.pop("serviceType", UNSET))


        def _parse_technology(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        technology = _parse_technology(d.pop("technology", UNSET))


        def _parse_poi_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        poi_id = _parse_poi_id(d.pop("poiId", UNSET))


        def _parse_poi_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        poi_name = _parse_poi_name(d.pop("poiName", UNSET))


        fibre_uplift_sq = cls(
            serviceability_class=serviceability_class,
            service_level_region=service_level_region,
            service_type=service_type,
            technology=technology,
            poi_id=poi_id,
            poi_name=poi_name,
        )


        fibre_uplift_sq.additional_properties = d
        return fibre_uplift_sq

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
