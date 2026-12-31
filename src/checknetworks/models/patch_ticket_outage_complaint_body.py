from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.complaint_cause_type_1 import check_complaint_cause_type_1
from ..models.complaint_cause_type_1 import ComplaintCauseType1
from ..models.complaint_cause_type_2_type_1 import check_complaint_cause_type_2_type_1
from ..models.complaint_cause_type_2_type_1 import ComplaintCauseType2Type1
from ..models.complaint_cause_type_3_type_1 import check_complaint_cause_type_3_type_1
from ..models.complaint_cause_type_3_type_1 import ComplaintCauseType3Type1
from ..models.network_outage_complaint_urgent_reason_type_1 import check_network_outage_complaint_urgent_reason_type_1
from ..models.network_outage_complaint_urgent_reason_type_1 import NetworkOutageComplaintUrgentReasonType1
from ..models.network_outage_complaint_urgent_reason_type_2_type_1 import check_network_outage_complaint_urgent_reason_type_2_type_1
from ..models.network_outage_complaint_urgent_reason_type_2_type_1 import NetworkOutageComplaintUrgentReasonType2Type1
from ..models.network_outage_complaint_urgent_reason_type_3_type_1 import check_network_outage_complaint_urgent_reason_type_3_type_1
from ..models.network_outage_complaint_urgent_reason_type_3_type_1 import NetworkOutageComplaintUrgentReasonType3Type1
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PatchTicketOutageComplaintBody")



@_attrs_define
class PatchTicketOutageComplaintBody:
    """ 
        Attributes:
            urgent_reason (NetworkOutageComplaintUrgentReasonType1 | NetworkOutageComplaintUrgentReasonType2Type1 |
                NetworkOutageComplaintUrgentReasonType3Type1 | None | Unset): Why a network outage complaint is urgent:
                `safety_or_health_risk` when the outage puts someone's safety or health at serious risk, or
                `priority_assistance` when the service has Priority Assistance. Null when it is not urgent.
            outage (None | str | Unset): The reference of the outage it is about, as `GET /outages` gives it. Example:
                OUT-7K3F9Q.
            representative_name (None | str | Unset): The person speaking for your end user.
            representative_contact (None | str | Unset): That person's phone number or email address.
            investigation (None | str | Unset): What you found.
            agreed_actions (None | str | Unset): What you agreed with your end user, including any offer they accepted.
            cause (ComplaintCauseType1 | ComplaintCauseType2Type1 | ComplaintCauseType3Type1 | None | Unset): What caused
                the complaint, for the quarterly analysis you must do. `billing`: a wrong charge, credit or payment. `fault`: a
                service fault or outage. `connection`: a late or failed connection, change or number transfer. `contract`: what
                was promised or explained, or a cancellation. `customer_service`: how they were treated. `credit`: a credit
                check, debt collection, hardship or disconnection. `privacy`: their personal information, or a scam. Null until
                you choose one. Example: fault.
     """

    urgent_reason: NetworkOutageComplaintUrgentReasonType1 | NetworkOutageComplaintUrgentReasonType2Type1 | NetworkOutageComplaintUrgentReasonType3Type1 | None | Unset = UNSET
    outage: None | str | Unset = UNSET
    representative_name: None | str | Unset = UNSET
    representative_contact: None | str | Unset = UNSET
    investigation: None | str | Unset = UNSET
    agreed_actions: None | str | Unset = UNSET
    cause: ComplaintCauseType1 | ComplaintCauseType2Type1 | ComplaintCauseType3Type1 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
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

        representative_name: None | str | Unset
        if isinstance(self.representative_name, Unset):
            representative_name = UNSET
        else:
            representative_name = self.representative_name

        representative_contact: None | str | Unset
        if isinstance(self.representative_contact, Unset):
            representative_contact = UNSET
        else:
            representative_contact = self.representative_contact

        investigation: None | str | Unset
        if isinstance(self.investigation, Unset):
            investigation = UNSET
        else:
            investigation = self.investigation

        agreed_actions: None | str | Unset
        if isinstance(self.agreed_actions, Unset):
            agreed_actions = UNSET
        else:
            agreed_actions = self.agreed_actions

        cause: None | str | Unset
        if isinstance(self.cause, Unset):
            cause = UNSET
        elif isinstance(self.cause, str):
            cause = self.cause
        elif isinstance(self.cause, str):
            cause = self.cause
        elif isinstance(self.cause, str):
            cause = self.cause
        else:
            cause = self.cause


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if urgent_reason is not UNSET:
            field_dict["urgentReason"] = urgent_reason
        if outage is not UNSET:
            field_dict["outage"] = outage
        if representative_name is not UNSET:
            field_dict["representativeName"] = representative_name
        if representative_contact is not UNSET:
            field_dict["representativeContact"] = representative_contact
        if investigation is not UNSET:
            field_dict["investigation"] = investigation
        if agreed_actions is not UNSET:
            field_dict["agreedActions"] = agreed_actions
        if cause is not UNSET:
            field_dict["cause"] = cause

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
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


        def _parse_representative_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        representative_name = _parse_representative_name(d.pop("representativeName", UNSET))


        def _parse_representative_contact(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        representative_contact = _parse_representative_contact(d.pop("representativeContact", UNSET))


        def _parse_investigation(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        investigation = _parse_investigation(d.pop("investigation", UNSET))


        def _parse_agreed_actions(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        agreed_actions = _parse_agreed_actions(d.pop("agreedActions", UNSET))


        def _parse_cause(data: object) -> ComplaintCauseType1 | ComplaintCauseType2Type1 | ComplaintCauseType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_complaint_cause_type_1 = check_complaint_cause_type_1(data)



                return componentsschemas_complaint_cause_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_complaint_cause_type_2_type_1 = check_complaint_cause_type_2_type_1(data)



                return componentsschemas_complaint_cause_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_complaint_cause_type_3_type_1 = check_complaint_cause_type_3_type_1(data)



                return componentsschemas_complaint_cause_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ComplaintCauseType1 | ComplaintCauseType2Type1 | ComplaintCauseType3Type1 | None | Unset, data)

        cause = _parse_cause(d.pop("cause", UNSET))


        patch_ticket_outage_complaint_body = cls(
            urgent_reason=urgent_reason,
            outage=outage,
            representative_name=representative_name,
            representative_contact=representative_contact,
            investigation=investigation,
            agreed_actions=agreed_actions,
            cause=cause,
        )


        patch_ticket_outage_complaint_body.additional_properties = d
        return patch_ticket_outage_complaint_body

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
