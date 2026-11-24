from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.work_zone_primary_access_technology import check_work_zone_primary_access_technology
from ..models.work_zone_primary_access_technology import WorkZonePrimaryAccessTechnology
from ..models.work_zone_region import check_work_zone_region
from ..models.work_zone_region import WorkZoneRegion
from ..models.work_zone_serviceability_class import check_work_zone_serviceability_class
from ..models.work_zone_serviceability_class import WorkZoneServiceabilityClass
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="WorkZone")



@_attrs_define
class WorkZone:
    """ 
        Attributes:
            primary_access_technology (WorkZonePrimaryAccessTechnology | Unset): Primary Access Technology Example: Fibre.
            serviceability_class (WorkZoneServiceabilityClass | Unset): Service Class Example: 1.
            csa_id (str | Unset): CSA ID
            region (WorkZoneRegion | Unset): Region the zone is located in Example: Isolated.
     """

    primary_access_technology: WorkZonePrimaryAccessTechnology | Unset = UNSET
    serviceability_class: WorkZoneServiceabilityClass | Unset = UNSET
    csa_id: str | Unset = UNSET
    region: WorkZoneRegion | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        primary_access_technology: str | Unset = UNSET
        if not isinstance(self.primary_access_technology, Unset):
            primary_access_technology = self.primary_access_technology


        serviceability_class: str | Unset = UNSET
        if not isinstance(self.serviceability_class, Unset):
            serviceability_class = self.serviceability_class


        csa_id = self.csa_id

        region: str | Unset = UNSET
        if not isinstance(self.region, Unset):
            region = self.region



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if primary_access_technology is not UNSET:
            field_dict["primaryAccessTechnology"] = primary_access_technology
        if serviceability_class is not UNSET:
            field_dict["serviceabilityClass"] = serviceability_class
        if csa_id is not UNSET:
            field_dict["csaID"] = csa_id
        if region is not UNSET:
            field_dict["region"] = region

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _primary_access_technology = d.pop("primaryAccessTechnology", UNSET)
        primary_access_technology: WorkZonePrimaryAccessTechnology | Unset
        if isinstance(_primary_access_technology,  Unset):
            primary_access_technology = UNSET
        else:
            primary_access_technology = check_work_zone_primary_access_technology(_primary_access_technology)




        _serviceability_class = d.pop("serviceabilityClass", UNSET)
        serviceability_class: WorkZoneServiceabilityClass | Unset
        if isinstance(_serviceability_class,  Unset):
            serviceability_class = UNSET
        else:
            serviceability_class = check_work_zone_serviceability_class(_serviceability_class)




        csa_id = d.pop("csaID", UNSET)

        _region = d.pop("region", UNSET)
        region: WorkZoneRegion | Unset
        if isinstance(_region,  Unset):
            region = UNSET
        else:
            region = check_work_zone_region(_region)




        work_zone = cls(
            primary_access_technology=primary_access_technology,
            serviceability_class=serviceability_class,
            csa_id=csa_id,
            region=region,
        )


        work_zone.additional_properties = d
        return work_zone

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
