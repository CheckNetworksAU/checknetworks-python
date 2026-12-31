from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.network_outage_complaint_urgent_reason_type_1 import check_network_outage_complaint_urgent_reason_type_1
from ..models.network_outage_complaint_urgent_reason_type_1 import NetworkOutageComplaintUrgentReasonType1
from ..models.network_outage_complaint_urgent_reason_type_2_type_1 import check_network_outage_complaint_urgent_reason_type_2_type_1
from ..models.network_outage_complaint_urgent_reason_type_2_type_1 import NetworkOutageComplaintUrgentReasonType2Type1
from ..models.network_outage_complaint_urgent_reason_type_3_type_1 import check_network_outage_complaint_urgent_reason_type_3_type_1
from ..models.network_outage_complaint_urgent_reason_type_3_type_1 import NetworkOutageComplaintUrgentReasonType3Type1
from ..models.post_ticket_outage_complaint_body_determination import check_post_ticket_outage_complaint_body_determination
from ..models.post_ticket_outage_complaint_body_determination import PostTicketOutageComplaintBodyDetermination
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PostTicketOutageComplaintBody")



@_attrs_define
class PostTicketOutageComplaintBody:
    """ 
        Attributes:
            determination (PostTicketOutageComplaintBodyDetermination):
            urgent_reason (NetworkOutageComplaintUrgentReasonType1 | NetworkOutageComplaintUrgentReasonType2Type1 |
                NetworkOutageComplaintUrgentReasonType3Type1 | None | Unset): Why a network outage complaint is urgent:
                `safety_or_health_risk` when the outage puts someone's safety or health at serious risk, or
                `priority_assistance` when the service has Priority Assistance. Null when it is not urgent.
            outage (None | str | Unset): The reference of the outage it is about, as `GET /outages` gives it. Example:
                OUT-7K3F9Q.
            note (None | str | Unset): Why you decided this, for your record. Your end user doesn't see it.
     """

    determination: PostTicketOutageComplaintBodyDetermination
    urgent_reason: NetworkOutageComplaintUrgentReasonType1 | NetworkOutageComplaintUrgentReasonType2Type1 | NetworkOutageComplaintUrgentReasonType3Type1 | None | Unset = UNSET
    outage: None | str | Unset = UNSET
    note: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        determination: str = self.determination

        urgent_reason: None | str | Unset
        if isinstance(self.urgent_reason, Unset):
            urgent_reason = UNSET
        elif isinstance(self.urgent_reason, str):
            urgent_reason = self.urgent_reason
        elif isinstance(self.urgent_reason, str):
            urgent_reason = self.urgent_reason
        elif isinstance(self.urgent_reason, str):
            urgent_reason = self.urgent_reason
        else:
            urgent_reason = self.urgent_reason

        outage: None | str | Unset
        if isinstance(self.outage, Unset):
            outage = UNSET
        else:
            outage = self.outage

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "determination": determination,
        })
        if urgent_reason is not UNSET:
            field_dict["urgentReason"] = urgent_reason
        if outage is not UNSET:
            field_dict["outage"] = outage
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        determination = check_post_ticket_outage_complaint_body_determination(d.pop("determination"))




        def _parse_urgent_reason(data: object) -> NetworkOutageComplaintUrgentReasonType1 | NetworkOutageComplaintUrgentReasonType2Type1 | NetworkOutageComplaintUrgentReasonType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_network_outage_complaint_urgent_reason_type_1 = check_network_outage_complaint_urgent_reason_type_1(data)



                return componentsschemas_network_outage_complaint_urgent_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_network_outage_complaint_urgent_reason_type_2_type_1 = check_network_outage_complaint_urgent_reason_type_2_type_1(data)



                return componentsschemas_network_outage_complaint_urgent_reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_network_outage_complaint_urgent_reason_type_3_type_1 = check_network_outage_complaint_urgent_reason_type_3_type_1(data)



                return componentsschemas_network_outage_complaint_urgent_reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(NetworkOutageComplaintUrgentReasonType1 | NetworkOutageComplaintUrgentReasonType2Type1 | NetworkOutageComplaintUrgentReasonType3Type1 | None | Unset, data)

        urgent_reason = _parse_urgent_reason(d.pop("urgentReason", UNSET))


        def _parse_outage(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        outage = _parse_outage(d.pop("outage", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        post_ticket_outage_complaint_body = cls(
            determination=determination,
            urgent_reason=urgent_reason,
            outage=outage,
            note=note,
        )


        post_ticket_outage_complaint_body.additional_properties = d
        return post_ticket_outage_complaint_body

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
