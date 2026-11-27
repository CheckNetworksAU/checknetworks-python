from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.supporting_technology_primary_access_technology import check_supporting_technology_primary_access_technology
from ..models.supporting_technology_primary_access_technology import SupportingTechnologyPrimaryAccessTechnology
from ..models.supporting_technology_serviceability_class import check_supporting_technology_serviceability_class
from ..models.supporting_technology_serviceability_class import SupportingTechnologyServiceabilityClass
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SupportingTechnology")



@_attrs_define
class SupportingTechnology:
    """ 
        Attributes:
            business_fibre (bool | Unset): Indicates whether Business Grade Services over Fibre is available at the
                Location.
            primary_access_technology (SupportingTechnologyPrimaryAccessTechnology | Unset): Primary Access Technology
                Example: Fibre.
            alternative_technology (str | Unset): Another technology the location can move to. "Fibre" on an FTTN or FTTC
                premises means it is eligible for Fibre Uplift (`/nbn/service_qualification/fibre_uplift`). Example: Fibre.
            access_type (str | Unset): Whether this is the location's primary or secondary access. Example: Primary.
            serviceability_class (SupportingTechnologyServiceabilityClass | Unset): The servicability classes are:

                0 - Planned to be serviced by Fibre in the future (boundary status isnt In Service yet)
                1 - Serviceable by Fibre, no drop or NTD in place
                2 - Serviceable by Fibre, drop in place, no NTD in place
                3 - Serviceable by Fibre, drop and NTD in place
                4 - Planned to be serviced by Wireless
                5 - Serviceable by Wireless, CPE not installed
                6 - Serviceable by Wireless, CPE installed
                7 - Planned to be serviced by Satellite
                8 - Serviceable by Satellite, Satellite - NTD not installed
                9 - Serviceable by Satellite, Satellite - NTD installed
                10 - Planned to be serviceable by Copper
                11 - Serviceable by copper, active node present
                12 - Serviceable by copper, jumpering is required
                13 - Serviceable by copper, infrastructure in place
                20 - Planned to be serviced by HFC, outside plant does not exist
                21 - Serviceable by HFC, the location has a street TAP but requires a lead-in, PCD, internal tie cable, and
                wall-plate/socket
                22 - Serviceable by HFC, the location has a street TAP, lead-in & PCD in place, but no internal tie-cables with
                wall plates/sockets
                23 - Serviceable by HFC, the location has a wall-plate/socket but no HFC NTD
                24 - Serviceable by HFC, Location has a wall-plate/socket & HFC NTD and is Ready to Connect
                30 - Planned to be serviceable by FTTC
                31 - Serviceable by FTTC, no line available (NCD required)
                32 - Serviceable by FTTC, cut-in required (NCD required)
                33 - Serviceable by FTTC, cut-in complete (NCD required)
                34 - Serviceable by FTTC, infrastructure in place (Check NCD status) Example: 0.
            serviceability_class_reason (str | Unset): This value will contain the serviceability class reason for
                unserviceable Premises. It is not mandatory as only applicable for serviceability classes 0,4,7,10 and 20.
            serviceability_date (str | Unset): (Optional) Expected date when you can successfully submit an order. The value
                will be a DateTime stamp in UTC format.
                Example "yyyy-mmddThh:mm:ssZ".
            estimated_availability_date (str | Unset): (Optional) Expected date when you can successfully submit an EEAS
                order. The value will be a Date in ISO 8601 format.
                Example "YYYY-MM-DD".
     """

    business_fibre: bool | Unset = UNSET
    primary_access_technology: SupportingTechnologyPrimaryAccessTechnology | Unset = UNSET
    alternative_technology: str | Unset = UNSET
    access_type: str | Unset = UNSET
    serviceability_class: SupportingTechnologyServiceabilityClass | Unset = UNSET
    serviceability_class_reason: str | Unset = UNSET
    serviceability_date: str | Unset = UNSET
    estimated_availability_date: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        business_fibre = self.business_fibre

        primary_access_technology: str | Unset = UNSET
        if not isinstance(self.primary_access_technology, Unset):
            primary_access_technology = self.primary_access_technology


        alternative_technology = self.alternative_technology

        access_type = self.access_type

        serviceability_class: str | Unset = UNSET
        if not isinstance(self.serviceability_class, Unset):
            serviceability_class = self.serviceability_class


        serviceability_class_reason = self.serviceability_class_reason

        serviceability_date = self.serviceability_date

        estimated_availability_date = self.estimated_availability_date


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if business_fibre is not UNSET:
            field_dict["businessFibre"] = business_fibre
        if primary_access_technology is not UNSET:
            field_dict["primaryAccessTechnology"] = primary_access_technology
        if alternative_technology is not UNSET:
            field_dict["alternativeTechnology"] = alternative_technology
        if access_type is not UNSET:
            field_dict["accessType"] = access_type
        if serviceability_class is not UNSET:
            field_dict["serviceabilityClass"] = serviceability_class
        if serviceability_class_reason is not UNSET:
            field_dict["serviceabilityClassReason"] = serviceability_class_reason
        if serviceability_date is not UNSET:
            field_dict["serviceabilityDate"] = serviceability_date
        if estimated_availability_date is not UNSET:
            field_dict["estimatedAvailabilityDate"] = estimated_availability_date

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        business_fibre = d.pop("businessFibre", UNSET)

        _primary_access_technology = d.pop("primaryAccessTechnology", UNSET)
        primary_access_technology: SupportingTechnologyPrimaryAccessTechnology | Unset
        if isinstance(_primary_access_technology,  Unset):
            primary_access_technology = UNSET
        else:
            primary_access_technology = check_supporting_technology_primary_access_technology(_primary_access_technology)




        alternative_technology = d.pop("alternativeTechnology", UNSET)

        access_type = d.pop("accessType", UNSET)

        _serviceability_class = d.pop("serviceabilityClass", UNSET)
        serviceability_class: SupportingTechnologyServiceabilityClass | Unset
        if isinstance(_serviceability_class,  Unset):
            serviceability_class = UNSET
        else:
            serviceability_class = check_supporting_technology_serviceability_class(_serviceability_class)




        serviceability_class_reason = d.pop("serviceabilityClassReason", UNSET)

        serviceability_date = d.pop("serviceabilityDate", UNSET)

        estimated_availability_date = d.pop("estimatedAvailabilityDate", UNSET)

        supporting_technology = cls(
            business_fibre=business_fibre,
            primary_access_technology=primary_access_technology,
            alternative_technology=alternative_technology,
            access_type=access_type,
            serviceability_class=serviceability_class,
            serviceability_class_reason=serviceability_class_reason,
            serviceability_date=serviceability_date,
            estimated_availability_date=estimated_availability_date,
        )


        supporting_technology.additional_properties = d
        return supporting_technology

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
