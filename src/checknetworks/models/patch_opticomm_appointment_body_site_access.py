from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="PatchOpticommAppointmentBodySiteAccess")



@_attrs_define
class PatchOpticommAppointmentBodySiteAccess:
    """ The carrier's full site-access block.

        Attributes:
            access_instructions (str | Unset):
            accreditation_requirements (str | Unset):
            building_name (str | Unset):
            building_type (str | Unset):
            hazards_information (str | Unset):
            induction_requirements (str | Unset):
            notes (str | Unset):
            operational_hours (str | Unset):
            site_considerations (str | Unset):
            special_conditions (str | Unset):
     """

    access_instructions: str | Unset = UNSET
    accreditation_requirements: str | Unset = UNSET
    building_name: str | Unset = UNSET
    building_type: str | Unset = UNSET
    hazards_information: str | Unset = UNSET
    induction_requirements: str | Unset = UNSET
    notes: str | Unset = UNSET
    operational_hours: str | Unset = UNSET
    site_considerations: str | Unset = UNSET
    special_conditions: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        access_instructions = self.access_instructions

        accreditation_requirements = self.accreditation_requirements

        building_name = self.building_name

        building_type = self.building_type

        hazards_information = self.hazards_information

        induction_requirements = self.induction_requirements

        notes = self.notes

        operational_hours = self.operational_hours

        site_considerations = self.site_considerations

        special_conditions = self.special_conditions


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if access_instructions is not UNSET:
            field_dict["accessInstructions"] = access_instructions
        if accreditation_requirements is not UNSET:
            field_dict["accreditationRequirements"] = accreditation_requirements
        if building_name is not UNSET:
            field_dict["buildingName"] = building_name
        if building_type is not UNSET:
            field_dict["buildingType"] = building_type
        if hazards_information is not UNSET:
            field_dict["hazardsInformation"] = hazards_information
        if induction_requirements is not UNSET:
            field_dict["inductionRequirements"] = induction_requirements
        if notes is not UNSET:
            field_dict["notes"] = notes
        if operational_hours is not UNSET:
            field_dict["operationalHours"] = operational_hours
        if site_considerations is not UNSET:
            field_dict["siteConsiderations"] = site_considerations
        if special_conditions is not UNSET:
            field_dict["specialConditions"] = special_conditions

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        access_instructions = d.pop("accessInstructions", UNSET)

        accreditation_requirements = d.pop("accreditationRequirements", UNSET)

        building_name = d.pop("buildingName", UNSET)

        building_type = d.pop("buildingType", UNSET)

        hazards_information = d.pop("hazardsInformation", UNSET)

        induction_requirements = d.pop("inductionRequirements", UNSET)

        notes = d.pop("notes", UNSET)

        operational_hours = d.pop("operationalHours", UNSET)

        site_considerations = d.pop("siteConsiderations", UNSET)

        special_conditions = d.pop("specialConditions", UNSET)

        patch_opticomm_appointment_body_site_access = cls(
            access_instructions=access_instructions,
            accreditation_requirements=accreditation_requirements,
            building_name=building_name,
            building_type=building_type,
            hazards_information=hazards_information,
            induction_requirements=induction_requirements,
            notes=notes,
            operational_hours=operational_hours,
            site_considerations=site_considerations,
            special_conditions=special_conditions,
        )


        patch_opticomm_appointment_body_site_access.additional_properties = d
        return patch_opticomm_appointment_body_site_access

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
