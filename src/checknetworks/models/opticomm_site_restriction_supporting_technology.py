from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="OpticommSiteRestrictionSupportingTechnology")



@_attrs_define
class OpticommSiteRestrictionSupportingTechnology:
    """ 
        Attributes:
            primary_access_technology (str | Unset):  Example: FTTP.
            serviceability_class (int | Unset):  Example: 3.
            serviceability_date (datetime.date | Unset):
            base_type (str | Unset):
            schema_location (str | Unset):
            type_ (str | Unset):
     """

    primary_access_technology: str | Unset = UNSET
    serviceability_class: int | Unset = UNSET
    serviceability_date: datetime.date | Unset = UNSET
    base_type: str | Unset = UNSET
    schema_location: str | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        primary_access_technology = self.primary_access_technology

        serviceability_class = self.serviceability_class

        serviceability_date: str | Unset = UNSET
        if not isinstance(self.serviceability_date, Unset):
            serviceability_date = self.serviceability_date.isoformat()

        base_type = self.base_type

        schema_location = self.schema_location

        type_ = self.type_


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if primary_access_technology is not UNSET:
            field_dict["primaryAccessTechnology"] = primary_access_technology
        if serviceability_class is not UNSET:
            field_dict["serviceabilityClass"] = serviceability_class
        if serviceability_date is not UNSET:
            field_dict["serviceabilityDate"] = serviceability_date
        if base_type is not UNSET:
            field_dict["@baseType"] = base_type
        if schema_location is not UNSET:
            field_dict["@schemaLocation"] = schema_location
        if type_ is not UNSET:
            field_dict["@type"] = type_

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        primary_access_technology = d.pop("primaryAccessTechnology", UNSET)

        serviceability_class = d.pop("serviceabilityClass", UNSET)

        _serviceability_date = d.pop("serviceabilityDate", UNSET)
        serviceability_date: datetime.date | Unset
        if isinstance(_serviceability_date,  Unset):
            serviceability_date = UNSET
        else:
            serviceability_date = datetime.date.fromisoformat(_serviceability_date)




        base_type = d.pop("@baseType", UNSET)

        schema_location = d.pop("@schemaLocation", UNSET)

        type_ = d.pop("@type", UNSET)

        opticomm_site_restriction_supporting_technology = cls(
            primary_access_technology=primary_access_technology,
            serviceability_class=serviceability_class,
            serviceability_date=serviceability_date,
            base_type=base_type,
            schema_location=schema_location,
            type_=type_,
        )


        opticomm_site_restriction_supporting_technology.additional_properties = d
        return opticomm_site_restriction_supporting_technology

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
