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
from ..models.complaint_contact_method import check_complaint_contact_method
from ..models.complaint_contact_method import ComplaintContactMethod
from ..models.post_ticket_complaint_outcome_body_outcome import check_post_ticket_complaint_outcome_body_outcome
from ..models.post_ticket_complaint_outcome_body_outcome import PostTicketComplaintOutcomeBodyOutcome
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="PostTicketComplaintOutcomeBody")



@_attrs_define
class PostTicketComplaintOutcomeBody:
    """ 
        Attributes:
            outcome (PostTicketComplaintOutcomeBodyOutcome):  Example: withdrawn.
            reason (None | str | Unset): Needed with `closed_no_further_action`, and sent to your end user.
            consent_method (ComplaintContactMethod | Unset): How the consumer was contacted, or how they told you. Example:
                phone.
            consent_at (datetime.datetime | None | Unset): When they agreed. The time of the call if you leave it out.
                Example: 2027-01-14T09:00:00+10:00.
            unable_to_contact (bool | Unset):  Default: False.
            cause (ComplaintCauseType1 | ComplaintCauseType2Type1 | ComplaintCauseType3Type1 | None | Unset): What caused
                the complaint, for the quarterly analysis you must do. `billing`: a wrong charge, credit or payment. `fault`: a
                service fault or outage. `connection`: a late or failed connection, change or number transfer. `contract`: what
                was promised or explained, or a cancellation. `customer_service`: how they were treated. `credit`: a credit
                check, debt collection, hardship or disconnection. `privacy`: their personal information, or a scam. Null until
                you choose one. Example: fault.
     """

    outcome: PostTicketComplaintOutcomeBodyOutcome
    reason: None | str | Unset = UNSET
    consent_method: ComplaintContactMethod | Unset = UNSET
    consent_at: datetime.datetime | None | Unset = UNSET
    unable_to_contact: bool | Unset = False
    cause: ComplaintCauseType1 | ComplaintCauseType2Type1 | ComplaintCauseType3Type1 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        outcome: str = self.outcome

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        consent_method: str | Unset = UNSET
        if not isinstance(self.consent_method, Unset):
            consent_method = self.consent_method


        consent_at: None | str | Unset
        if isinstance(self.consent_at, Unset):
            consent_at = UNSET
        elif isinstance(self.consent_at, datetime.datetime):
            consent_at = self.consent_at.isoformat()
        else:
            consent_at = self.consent_at

        unable_to_contact = self.unable_to_contact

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
            "outcome": outcome,
        })
        if reason is not UNSET:
            field_dict["reason"] = reason
        if consent_method is not UNSET:
            field_dict["consentMethod"] = consent_method
        if consent_at is not UNSET:
            field_dict["consentAt"] = consent_at
        if unable_to_contact is not UNSET:
            field_dict["unableToContact"] = unable_to_contact
        if cause is not UNSET:
            field_dict["cause"] = cause

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        outcome = check_post_ticket_complaint_outcome_body_outcome(d.pop("outcome"))




        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        _consent_method = d.pop("consentMethod", UNSET)
        consent_method: ComplaintContactMethod | Unset
        if isinstance(_consent_method,  Unset):
            consent_method = UNSET
        else:
            consent_method = check_complaint_contact_method(_consent_method)




        def _parse_consent_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                consent_at_type_0 = datetime.datetime.fromisoformat(data)



                return consent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        consent_at = _parse_consent_at(d.pop("consentAt", UNSET))


        unable_to_contact = d.pop("unableToContact", UNSET)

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


        post_ticket_complaint_outcome_body = cls(
            outcome=outcome,
            reason=reason,
            consent_method=consent_method,
            consent_at=consent_at,
            unable_to_contact=unable_to_contact,
            cause=cause,
        )


        post_ticket_complaint_outcome_body.additional_properties = d
        return post_ticket_complaint_outcome_body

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
