from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="SupportingRelatedLocationFeatures")



@_attrs_define
class SupportingRelatedLocationFeatures:
    """ 
        Attributes:
            network_boundary_point (str | Unset):  Example: Telecommunications Outlet.
            new_developments_charge_applies (bool | Unset):
            non_premise_location (str | Unset):  Example: No.
            mdu (bool | Unset): Whether the location is in a multi-dwelling unit.
            in_home_amplifier (bool | Unset):
            location_use_indicator (str | Unset):
            self_and_rsp_professional_install_eligible (bool | Unset):
            safety_critical_service_alert (bool | Unset):
            fibre_build_category (str | Unset): The Enterprise Ethernet fibre build category, on an Enterprise Ethernet
                qualification. Example: A.
     """

    network_boundary_point: str | Unset = UNSET
    new_developments_charge_applies: bool | Unset = UNSET
    non_premise_location: str | Unset = UNSET
    mdu: bool | Unset = UNSET
    in_home_amplifier: bool | Unset = UNSET
    location_use_indicator: str | Unset = UNSET
    self_and_rsp_professional_install_eligible: bool | Unset = UNSET
    safety_critical_service_alert: bool | Unset = UNSET
    fibre_build_category: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        network_boundary_point = self.network_boundary_point

        new_developments_charge_applies = self.new_developments_charge_applies

        non_premise_location = self.non_premise_location

        mdu = self.mdu

        in_home_amplifier = self.in_home_amplifier

        location_use_indicator = self.location_use_indicator

        self_and_rsp_professional_install_eligible = self.self_and_rsp_professional_install_eligible

        safety_critical_service_alert = self.safety_critical_service_alert

        fibre_build_category = self.fibre_build_category


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if network_boundary_point is not UNSET:
            field_dict["networkBoundaryPoint"] = network_boundary_point
        if new_developments_charge_applies is not UNSET:
            field_dict["newDevelopmentsChargeApplies"] = new_developments_charge_applies
        if non_premise_location is not UNSET:
            field_dict["nonPremiseLocation"] = non_premise_location
        if mdu is not UNSET:
            field_dict["MDU"] = mdu
        if in_home_amplifier is not UNSET:
            field_dict["inHomeAmplifier"] = in_home_amplifier
        if location_use_indicator is not UNSET:
            field_dict["locationUseIndicator"] = location_use_indicator
        if self_and_rsp_professional_install_eligible is not UNSET:
            field_dict["selfAndRSPProfessionalInstallEligible"] = self_and_rsp_professional_install_eligible
        if safety_critical_service_alert is not UNSET:
            field_dict["safetyCriticalServiceAlert"] = safety_critical_service_alert
        if fibre_build_category is not UNSET:
            field_dict["fibreBuildCategory"] = fibre_build_category

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        network_boundary_point = d.pop("networkBoundaryPoint", UNSET)

        new_developments_charge_applies = d.pop("newDevelopmentsChargeApplies", UNSET)

        non_premise_location = d.pop("nonPremiseLocation", UNSET)

        mdu = d.pop("MDU", UNSET)

        in_home_amplifier = d.pop("inHomeAmplifier", UNSET)

        location_use_indicator = d.pop("locationUseIndicator", UNSET)

        self_and_rsp_professional_install_eligible = d.pop("selfAndRSPProfessionalInstallEligible", UNSET)

        safety_critical_service_alert = d.pop("safetyCriticalServiceAlert", UNSET)

        fibre_build_category = d.pop("fibreBuildCategory", UNSET)

        supporting_related_location_features = cls(
            network_boundary_point=network_boundary_point,
            new_developments_charge_applies=new_developments_charge_applies,
            non_premise_location=non_premise_location,
            mdu=mdu,
            in_home_amplifier=in_home_amplifier,
            location_use_indicator=location_use_indicator,
            self_and_rsp_professional_install_eligible=self_and_rsp_professional_install_eligible,
            safety_critical_service_alert=safety_critical_service_alert,
            fibre_build_category=fibre_build_category,
        )


        supporting_related_location_features.additional_properties = d
        return supporting_related_location_features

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
