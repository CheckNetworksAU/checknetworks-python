from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.patch_opticomm_appointment_body_appointment_slot import PatchOpticommAppointmentBodyAppointmentSlot
  from ..models.patch_opticomm_appointment_body_end_user_contact_item import PatchOpticommAppointmentBodyEndUserContactItem
  from ..models.patch_opticomm_appointment_body_site_access import PatchOpticommAppointmentBodySiteAccess





T = TypeVar("T", bound="PatchOpticommAppointmentBody")



@_attrs_define
class PatchOpticommAppointmentBody:
    """ 
        Attributes:
            external_id (str | Unset):
            appointment_slot (PatchOpticommAppointmentBodyAppointmentSlot | Unset):
            end_user_contact (list[PatchOpticommAppointmentBodyEndUserContactItem] | Unset):
            site_access (PatchOpticommAppointmentBodySiteAccess | Unset): The carrier's full site-access block.
     """

    external_id: str | Unset = UNSET
    appointment_slot: PatchOpticommAppointmentBodyAppointmentSlot | Unset = UNSET
    end_user_contact: list[PatchOpticommAppointmentBodyEndUserContactItem] | Unset = UNSET
    site_access: PatchOpticommAppointmentBodySiteAccess | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.patch_opticomm_appointment_body_appointment_slot import PatchOpticommAppointmentBodyAppointmentSlot # noqa: PLC0415
        from ..models.patch_opticomm_appointment_body_end_user_contact_item import PatchOpticommAppointmentBodyEndUserContactItem # noqa: PLC0415
        from ..models.patch_opticomm_appointment_body_site_access import PatchOpticommAppointmentBodySiteAccess # noqa: PLC0415
        external_id = self.external_id

        appointment_slot: dict[str, Any] | Unset = UNSET
        if not isinstance(self.appointment_slot, Unset):
            appointment_slot = self.appointment_slot.to_dict()

        end_user_contact: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.end_user_contact, Unset):
            end_user_contact = []
            for end_user_contact_item_data in self.end_user_contact:
                end_user_contact_item = end_user_contact_item_data.to_dict()
                end_user_contact.append(end_user_contact_item)



        site_access: dict[str, Any] | Unset = UNSET
        if not isinstance(self.site_access, Unset):
            site_access = self.site_access.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if external_id is not UNSET:
            field_dict["externalId"] = external_id
        if appointment_slot is not UNSET:
            field_dict["appointmentSlot"] = appointment_slot
        if end_user_contact is not UNSET:
            field_dict["endUserContact"] = end_user_contact
        if site_access is not UNSET:
            field_dict["siteAccess"] = site_access

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.patch_opticomm_appointment_body_appointment_slot import PatchOpticommAppointmentBodyAppointmentSlot # noqa: PLC0415
        from ..models.patch_opticomm_appointment_body_end_user_contact_item import PatchOpticommAppointmentBodyEndUserContactItem # noqa: PLC0415
        from ..models.patch_opticomm_appointment_body_site_access import PatchOpticommAppointmentBodySiteAccess # noqa: PLC0415
        d = dict(src_dict)
        external_id = d.pop("externalId", UNSET)

        _appointment_slot = d.pop("appointmentSlot", UNSET)
        appointment_slot: PatchOpticommAppointmentBodyAppointmentSlot | Unset
        if isinstance(_appointment_slot,  Unset):
            appointment_slot = UNSET
        else:
            appointment_slot = PatchOpticommAppointmentBodyAppointmentSlot.from_dict(_appointment_slot)




        _end_user_contact = d.pop("endUserContact", UNSET)
        end_user_contact: list[PatchOpticommAppointmentBodyEndUserContactItem] | Unset = UNSET
        if _end_user_contact is not UNSET:
            end_user_contact = []
            for end_user_contact_item_data in _end_user_contact:
                end_user_contact_item = PatchOpticommAppointmentBodyEndUserContactItem.from_dict(end_user_contact_item_data)



                end_user_contact.append(end_user_contact_item)


        _site_access = d.pop("siteAccess", UNSET)
        site_access: PatchOpticommAppointmentBodySiteAccess | Unset
        if isinstance(_site_access,  Unset):
            site_access = UNSET
        else:
            site_access = PatchOpticommAppointmentBodySiteAccess.from_dict(_site_access)




        patch_opticomm_appointment_body = cls(
            external_id=external_id,
            appointment_slot=appointment_slot,
            end_user_contact=end_user_contact,
            site_access=site_access,
        )


        patch_opticomm_appointment_body.additional_properties = d
        return patch_opticomm_appointment_body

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
