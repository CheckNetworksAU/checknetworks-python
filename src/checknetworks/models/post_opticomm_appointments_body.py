from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_opticomm_appointments_body_appointment_sla import check_post_opticomm_appointments_body_appointment_sla
from ..models.post_opticomm_appointments_body_appointment_sla import PostOpticommAppointmentsBodyAppointmentSLA
from ..models.post_opticomm_appointments_body_appointment_type import check_post_opticomm_appointments_body_appointment_type
from ..models.post_opticomm_appointments_body_appointment_type import PostOpticommAppointmentsBodyAppointmentType
from ..models.post_opticomm_appointments_body_demand_type import check_post_opticomm_appointments_body_demand_type
from ..models.post_opticomm_appointments_body_demand_type import PostOpticommAppointmentsBodyDemandType
from ..models.post_opticomm_appointments_body_end_user_type import check_post_opticomm_appointments_body_end_user_type
from ..models.post_opticomm_appointments_body_end_user_type import PostOpticommAppointmentsBodyEndUserType
from ..models.post_opticomm_appointments_body_priority_assist import check_post_opticomm_appointments_body_priority_assist
from ..models.post_opticomm_appointments_body_priority_assist import PostOpticommAppointmentsBodyPriorityAssist
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.post_opticomm_appointments_body_appointment_slot import PostOpticommAppointmentsBodyAppointmentSlot
  from ..models.post_opticomm_appointments_body_end_user_contact_item import PostOpticommAppointmentsBodyEndUserContactItem
  from ..models.post_opticomm_appointments_body_place import PostOpticommAppointmentsBodyPlace
  from ..models.post_opticomm_appointments_body_site_access import PostOpticommAppointmentsBodySiteAccess





T = TypeVar("T", bound="PostOpticommAppointmentsBody")



@_attrs_define
class PostOpticommAppointmentsBody:
    """ 
        Attributes:
            demand_type (PostOpticommAppointmentsBodyDemandType):
            place (PostOpticommAppointmentsBodyPlace):
            appointment_slot (PostOpticommAppointmentsBodyAppointmentSlot):
            end_user_contact (list[PostOpticommAppointmentsBodyEndUserContactItem]):
            external_id (str | Unset): Your reference for the appointment.
            appointment_type (PostOpticommAppointmentsBodyAppointmentType | Unset):
            appointment_sla (PostOpticommAppointmentsBodyAppointmentSLA | Unset):
            end_user_type (PostOpticommAppointmentsBodyEndUserType | Unset):
            priority_assist (PostOpticommAppointmentsBodyPriorityAssist | Unset): We send this to the carrier as its
                priority assist flag. "Yes" is accepted only for a customer on our Priority Assistance register. That is the end
                user named in `endUser`, or the account or your own end user when none is named. Otherwise we refuse the
                reservation with a 422 on `priorityAssist` before we ask the carrier.
            end_user (str | Unset): The number of the end user the appointment is for, as `POST /data/orders` takes it. This
                field is ours, not the carrier's. With `priorityAssist` "Yes", that end user's registration is the one that
                counts. An end user that is not this account's is refused with a 422 on `priorityAssist`. If you leave it out,
                the account's own registration counts, or the one on your own end user (made when you register yourself).
                Another end user's registration counts only when you name that end user.
            site_access (PostOpticommAppointmentsBodySiteAccess | Unset): The carrier's full site-access block.
     """

    demand_type: PostOpticommAppointmentsBodyDemandType
    place: PostOpticommAppointmentsBodyPlace
    appointment_slot: PostOpticommAppointmentsBodyAppointmentSlot
    end_user_contact: list[PostOpticommAppointmentsBodyEndUserContactItem]
    external_id: str | Unset = UNSET
    appointment_type: PostOpticommAppointmentsBodyAppointmentType | Unset = UNSET
    appointment_sla: PostOpticommAppointmentsBodyAppointmentSLA | Unset = UNSET
    end_user_type: PostOpticommAppointmentsBodyEndUserType | Unset = UNSET
    priority_assist: PostOpticommAppointmentsBodyPriorityAssist | Unset = UNSET
    end_user: str | Unset = UNSET
    site_access: PostOpticommAppointmentsBodySiteAccess | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.post_opticomm_appointments_body_appointment_slot import PostOpticommAppointmentsBodyAppointmentSlot # noqa: PLC0415
        from ..models.post_opticomm_appointments_body_end_user_contact_item import PostOpticommAppointmentsBodyEndUserContactItem # noqa: PLC0415
        from ..models.post_opticomm_appointments_body_place import PostOpticommAppointmentsBodyPlace # noqa: PLC0415
        from ..models.post_opticomm_appointments_body_site_access import PostOpticommAppointmentsBodySiteAccess # noqa: PLC0415
        demand_type: str = self.demand_type

        place = self.place.to_dict()

        appointment_slot = self.appointment_slot.to_dict()

        end_user_contact = []
        for end_user_contact_item_data in self.end_user_contact:
            end_user_contact_item = end_user_contact_item_data.to_dict()
            end_user_contact.append(end_user_contact_item)



        external_id = self.external_id

        appointment_type: str | Unset = UNSET
        if not isinstance(self.appointment_type, Unset):
            appointment_type = self.appointment_type


        appointment_sla: str | Unset = UNSET
        if not isinstance(self.appointment_sla, Unset):
            appointment_sla = self.appointment_sla


        end_user_type: str | Unset = UNSET
        if not isinstance(self.end_user_type, Unset):
            end_user_type = self.end_user_type


        priority_assist: str | Unset = UNSET
        if not isinstance(self.priority_assist, Unset):
            priority_assist = self.priority_assist


        end_user = self.end_user

        site_access: dict[str, Any] | Unset = UNSET
        if not isinstance(self.site_access, Unset):
            site_access = self.site_access.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "demandType": demand_type,
            "place": place,
            "appointmentSlot": appointment_slot,
            "endUserContact": end_user_contact,
        })
        if external_id is not UNSET:
            field_dict["externalId"] = external_id
        if appointment_type is not UNSET:
            field_dict["appointmentType"] = appointment_type
        if appointment_sla is not UNSET:
            field_dict["appointmentSLA"] = appointment_sla
        if end_user_type is not UNSET:
            field_dict["endUserType"] = end_user_type
        if priority_assist is not UNSET:
            field_dict["priorityAssist"] = priority_assist
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if site_access is not UNSET:
            field_dict["siteAccess"] = site_access

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_opticomm_appointments_body_appointment_slot import PostOpticommAppointmentsBodyAppointmentSlot # noqa: PLC0415
        from ..models.post_opticomm_appointments_body_end_user_contact_item import PostOpticommAppointmentsBodyEndUserContactItem # noqa: PLC0415
        from ..models.post_opticomm_appointments_body_place import PostOpticommAppointmentsBodyPlace # noqa: PLC0415
        from ..models.post_opticomm_appointments_body_site_access import PostOpticommAppointmentsBodySiteAccess # noqa: PLC0415
        d = dict(src_dict)
        demand_type = check_post_opticomm_appointments_body_demand_type(d.pop("demandType"))




        place = PostOpticommAppointmentsBodyPlace.from_dict(d.pop("place"))




        appointment_slot = PostOpticommAppointmentsBodyAppointmentSlot.from_dict(d.pop("appointmentSlot"))




        end_user_contact = []
        _end_user_contact = d.pop("endUserContact")
        for end_user_contact_item_data in (_end_user_contact):
            end_user_contact_item = PostOpticommAppointmentsBodyEndUserContactItem.from_dict(end_user_contact_item_data)



            end_user_contact.append(end_user_contact_item)


        external_id = d.pop("externalId", UNSET)

        _appointment_type = d.pop("appointmentType", UNSET)
        appointment_type: PostOpticommAppointmentsBodyAppointmentType | Unset
        if isinstance(_appointment_type,  Unset):
            appointment_type = UNSET
        else:
            appointment_type = check_post_opticomm_appointments_body_appointment_type(_appointment_type)




        _appointment_sla = d.pop("appointmentSLA", UNSET)
        appointment_sla: PostOpticommAppointmentsBodyAppointmentSLA | Unset
        if isinstance(_appointment_sla,  Unset):
            appointment_sla = UNSET
        else:
            appointment_sla = check_post_opticomm_appointments_body_appointment_sla(_appointment_sla)




        _end_user_type = d.pop("endUserType", UNSET)
        end_user_type: PostOpticommAppointmentsBodyEndUserType | Unset
        if isinstance(_end_user_type,  Unset):
            end_user_type = UNSET
        else:
            end_user_type = check_post_opticomm_appointments_body_end_user_type(_end_user_type)




        _priority_assist = d.pop("priorityAssist", UNSET)
        priority_assist: PostOpticommAppointmentsBodyPriorityAssist | Unset
        if isinstance(_priority_assist,  Unset):
            priority_assist = UNSET
        else:
            priority_assist = check_post_opticomm_appointments_body_priority_assist(_priority_assist)




        end_user = d.pop("endUser", UNSET)

        _site_access = d.pop("siteAccess", UNSET)
        site_access: PostOpticommAppointmentsBodySiteAccess | Unset
        if isinstance(_site_access,  Unset):
            site_access = UNSET
        else:
            site_access = PostOpticommAppointmentsBodySiteAccess.from_dict(_site_access)




        post_opticomm_appointments_body = cls(
            demand_type=demand_type,
            place=place,
            appointment_slot=appointment_slot,
            end_user_contact=end_user_contact,
            external_id=external_id,
            appointment_type=appointment_type,
            appointment_sla=appointment_sla,
            end_user_type=end_user_type,
            priority_assist=priority_assist,
            end_user=end_user,
            site_access=site_access,
        )


        post_opticomm_appointments_body.additional_properties = d
        return post_opticomm_appointments_body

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
