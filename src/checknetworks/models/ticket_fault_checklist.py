from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="TicketFaultChecklist")



@_attrs_define
class TicketFaultChecklist:
    """ The checklist answers given. A question left unanswered is absent.

        Attributes:
            new_service (bool | Unset): The service was connected recently and has never worked.
            devices_powered (bool | Unset): The end user's devices are powered on, and have been restarted.
            cabled_directly (bool | Unset): The router (or phone) is cabled straight to our equipment, with nothing between.
            site_availability (str | Unset): When someone is at the site to let a technician in. Example: Weekdays 8am to
                5pm.
            induction_needed (bool | Unset): A technician needs a site induction before they can enter.
     """

    new_service: bool | Unset = UNSET
    devices_powered: bool | Unset = UNSET
    cabled_directly: bool | Unset = UNSET
    site_availability: str | Unset = UNSET
    induction_needed: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        new_service = self.new_service

        devices_powered = self.devices_powered

        cabled_directly = self.cabled_directly

        site_availability = self.site_availability

        induction_needed = self.induction_needed


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if new_service is not UNSET:
            field_dict["newService"] = new_service
        if devices_powered is not UNSET:
            field_dict["devicesPowered"] = devices_powered
        if cabled_directly is not UNSET:
            field_dict["cabledDirectly"] = cabled_directly
        if site_availability is not UNSET:
            field_dict["siteAvailability"] = site_availability
        if induction_needed is not UNSET:
            field_dict["inductionNeeded"] = induction_needed

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        new_service = d.pop("newService", UNSET)

        devices_powered = d.pop("devicesPowered", UNSET)

        cabled_directly = d.pop("cabledDirectly", UNSET)

        site_availability = d.pop("siteAvailability", UNSET)

        induction_needed = d.pop("inductionNeeded", UNSET)

        ticket_fault_checklist = cls(
            new_service=new_service,
            devices_powered=devices_powered,
            cabled_directly=cabled_directly,
            site_availability=site_availability,
            induction_needed=induction_needed,
        )


        ticket_fault_checklist.additional_properties = d
        return ticket_fault_checklist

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
