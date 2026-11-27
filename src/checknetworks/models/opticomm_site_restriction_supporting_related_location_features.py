from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.opticomm_site_restriction_supporting_related_location_features_new_connection_charge import OpticommSiteRestrictionSupportingRelatedLocationFeaturesNewConnectionCharge
  from ..models.opticomm_site_restriction_supporting_related_location_features_new_developments_charge import OpticommSiteRestrictionSupportingRelatedLocationFeaturesNewDevelopmentsCharge





T = TypeVar("T", bound="OpticommSiteRestrictionSupportingRelatedLocationFeatures")



@_attrs_define
class OpticommSiteRestrictionSupportingRelatedLocationFeatures:
    """ Charges, activity flags and demand/transfer availability.

        Attributes:
            new_developments_charge_applies (bool | Unset):
            new_connection_charge_applies (bool | Unset):
            active_end_user_registration (bool | Unset):
            active_open_appointment (bool | Unset):
            active_open_order (bool | Unset):
            new_developments_charge (OpticommSiteRestrictionSupportingRelatedLocationFeaturesNewDevelopmentsCharge | Unset):
                Upstream ProductOfferingPrice (catalog hrefs omitted).
            new_connection_charge (OpticommSiteRestrictionSupportingRelatedLocationFeaturesNewConnectionCharge | Unset):
                Upstream ProductOfferingPrice (catalog hrefs omitted).
            demand_type_availability (list[str] | Unset):
            transfer_type_availability (list[str] | Unset):
            velocity_location (bool | Unset):
            velocity_status (str | Unset):
            velocity_ont_type (str | Unset):
            velocity_upgrade (bool | Unset):
            base_type (str | Unset):
            schema_location (str | Unset):
            type_ (str | Unset):
     """

    new_developments_charge_applies: bool | Unset = UNSET
    new_connection_charge_applies: bool | Unset = UNSET
    active_end_user_registration: bool | Unset = UNSET
    active_open_appointment: bool | Unset = UNSET
    active_open_order: bool | Unset = UNSET
    new_developments_charge: OpticommSiteRestrictionSupportingRelatedLocationFeaturesNewDevelopmentsCharge | Unset = UNSET
    new_connection_charge: OpticommSiteRestrictionSupportingRelatedLocationFeaturesNewConnectionCharge | Unset = UNSET
    demand_type_availability: list[str] | Unset = UNSET
    transfer_type_availability: list[str] | Unset = UNSET
    velocity_location: bool | Unset = UNSET
    velocity_status: str | Unset = UNSET
    velocity_ont_type: str | Unset = UNSET
    velocity_upgrade: bool | Unset = UNSET
    base_type: str | Unset = UNSET
    schema_location: str | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.opticomm_site_restriction_supporting_related_location_features_new_connection_charge import OpticommSiteRestrictionSupportingRelatedLocationFeaturesNewConnectionCharge # noqa: PLC0415
        from ..models.opticomm_site_restriction_supporting_related_location_features_new_developments_charge import OpticommSiteRestrictionSupportingRelatedLocationFeaturesNewDevelopmentsCharge # noqa: PLC0415
        new_developments_charge_applies = self.new_developments_charge_applies

        new_connection_charge_applies = self.new_connection_charge_applies

        active_end_user_registration = self.active_end_user_registration

        active_open_appointment = self.active_open_appointment

        active_open_order = self.active_open_order

        new_developments_charge: dict[str, Any] | Unset = UNSET
        if not isinstance(self.new_developments_charge, Unset):
            new_developments_charge = self.new_developments_charge.to_dict()

        new_connection_charge: dict[str, Any] | Unset = UNSET
        if not isinstance(self.new_connection_charge, Unset):
            new_connection_charge = self.new_connection_charge.to_dict()

        demand_type_availability: list[str] | Unset = UNSET
        if not isinstance(self.demand_type_availability, Unset):
            demand_type_availability = self.demand_type_availability



        transfer_type_availability: list[str] | Unset = UNSET
        if not isinstance(self.transfer_type_availability, Unset):
            transfer_type_availability = self.transfer_type_availability



        velocity_location = self.velocity_location

        velocity_status = self.velocity_status

        velocity_ont_type = self.velocity_ont_type

        velocity_upgrade = self.velocity_upgrade

        base_type = self.base_type

        schema_location = self.schema_location

        type_ = self.type_


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if new_developments_charge_applies is not UNSET:
            field_dict["newDevelopmentsChargeApplies"] = new_developments_charge_applies
        if new_connection_charge_applies is not UNSET:
            field_dict["newConnectionChargeApplies"] = new_connection_charge_applies
        if active_end_user_registration is not UNSET:
            field_dict["activeEndUserRegistration"] = active_end_user_registration
        if active_open_appointment is not UNSET:
            field_dict["activeOpenAppointment"] = active_open_appointment
        if active_open_order is not UNSET:
            field_dict["activeOpenOrder"] = active_open_order
        if new_developments_charge is not UNSET:
            field_dict["newDevelopmentsCharge"] = new_developments_charge
        if new_connection_charge is not UNSET:
            field_dict["newConnectionCharge"] = new_connection_charge
        if demand_type_availability is not UNSET:
            field_dict["demandTypeAvailability"] = demand_type_availability
        if transfer_type_availability is not UNSET:
            field_dict["transferTypeAvailability"] = transfer_type_availability
        if velocity_location is not UNSET:
            field_dict["velocityLocation"] = velocity_location
        if velocity_status is not UNSET:
            field_dict["velocityStatus"] = velocity_status
        if velocity_ont_type is not UNSET:
            field_dict["velocityOntType"] = velocity_ont_type
        if velocity_upgrade is not UNSET:
            field_dict["velocityUpgrade"] = velocity_upgrade
        if base_type is not UNSET:
            field_dict["@baseType"] = base_type
        if schema_location is not UNSET:
            field_dict["@schemaLocation"] = schema_location
        if type_ is not UNSET:
            field_dict["@type"] = type_

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.opticomm_site_restriction_supporting_related_location_features_new_connection_charge import OpticommSiteRestrictionSupportingRelatedLocationFeaturesNewConnectionCharge # noqa: PLC0415
        from ..models.opticomm_site_restriction_supporting_related_location_features_new_developments_charge import OpticommSiteRestrictionSupportingRelatedLocationFeaturesNewDevelopmentsCharge # noqa: PLC0415
        d = dict(src_dict)
        new_developments_charge_applies = d.pop("newDevelopmentsChargeApplies", UNSET)

        new_connection_charge_applies = d.pop("newConnectionChargeApplies", UNSET)

        active_end_user_registration = d.pop("activeEndUserRegistration", UNSET)

        active_open_appointment = d.pop("activeOpenAppointment", UNSET)

        active_open_order = d.pop("activeOpenOrder", UNSET)

        _new_developments_charge = d.pop("newDevelopmentsCharge", UNSET)
        new_developments_charge: OpticommSiteRestrictionSupportingRelatedLocationFeaturesNewDevelopmentsCharge | Unset
        if isinstance(_new_developments_charge,  Unset):
            new_developments_charge = UNSET
        else:
            new_developments_charge = OpticommSiteRestrictionSupportingRelatedLocationFeaturesNewDevelopmentsCharge.from_dict(_new_developments_charge)




        _new_connection_charge = d.pop("newConnectionCharge", UNSET)
        new_connection_charge: OpticommSiteRestrictionSupportingRelatedLocationFeaturesNewConnectionCharge | Unset
        if isinstance(_new_connection_charge,  Unset):
            new_connection_charge = UNSET
        else:
            new_connection_charge = OpticommSiteRestrictionSupportingRelatedLocationFeaturesNewConnectionCharge.from_dict(_new_connection_charge)




        demand_type_availability = cast(list[str], d.pop("demandTypeAvailability", UNSET))


        transfer_type_availability = cast(list[str], d.pop("transferTypeAvailability", UNSET))


        velocity_location = d.pop("velocityLocation", UNSET)

        velocity_status = d.pop("velocityStatus", UNSET)

        velocity_ont_type = d.pop("velocityOntType", UNSET)

        velocity_upgrade = d.pop("velocityUpgrade", UNSET)

        base_type = d.pop("@baseType", UNSET)

        schema_location = d.pop("@schemaLocation", UNSET)

        type_ = d.pop("@type", UNSET)

        opticomm_site_restriction_supporting_related_location_features = cls(
            new_developments_charge_applies=new_developments_charge_applies,
            new_connection_charge_applies=new_connection_charge_applies,
            active_end_user_registration=active_end_user_registration,
            active_open_appointment=active_open_appointment,
            active_open_order=active_open_order,
            new_developments_charge=new_developments_charge,
            new_connection_charge=new_connection_charge,
            demand_type_availability=demand_type_availability,
            transfer_type_availability=transfer_type_availability,
            velocity_location=velocity_location,
            velocity_status=velocity_status,
            velocity_ont_type=velocity_ont_type,
            velocity_upgrade=velocity_upgrade,
            base_type=base_type,
            schema_location=schema_location,
            type_=type_,
        )


        opticomm_site_restriction_supporting_related_location_features.additional_properties = d
        return opticomm_site_restriction_supporting_related_location_features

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
