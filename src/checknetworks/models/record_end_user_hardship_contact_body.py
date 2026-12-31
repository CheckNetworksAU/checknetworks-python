from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.record_end_user_hardship_contact_body_method import check_record_end_user_hardship_contact_body_method
from ..models.record_end_user_hardship_contact_body_method import RecordEndUserHardshipContactBodyMethod
from ..models.record_end_user_hardship_contact_body_outcome import check_record_end_user_hardship_contact_body_outcome
from ..models.record_end_user_hardship_contact_body_outcome import RecordEndUserHardshipContactBodyOutcome
from ..models.record_end_user_hardship_contact_body_proposed_action_type_1 import check_record_end_user_hardship_contact_body_proposed_action_type_1
from ..models.record_end_user_hardship_contact_body_proposed_action_type_1 import RecordEndUserHardshipContactBodyProposedActionType1
from ..models.record_end_user_hardship_contact_body_proposed_action_type_2_type_1 import check_record_end_user_hardship_contact_body_proposed_action_type_2_type_1
from ..models.record_end_user_hardship_contact_body_proposed_action_type_2_type_1 import RecordEndUserHardshipContactBodyProposedActionType2Type1
from ..models.record_end_user_hardship_contact_body_proposed_action_type_3_type_1 import check_record_end_user_hardship_contact_body_proposed_action_type_3_type_1
from ..models.record_end_user_hardship_contact_body_proposed_action_type_3_type_1 import RecordEndUserHardshipContactBodyProposedActionType3Type1
from ..models.record_end_user_hardship_contact_body_purpose import check_record_end_user_hardship_contact_body_purpose
from ..models.record_end_user_hardship_contact_body_purpose import RecordEndUserHardshipContactBodyPurpose
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="RecordEndUserHardshipContactBody")



@_attrs_define
class RecordEndUserHardshipContactBody:
    """ 
        Attributes:
            contacted_at (datetime.datetime): Not in the future.
            method (RecordEndUserHardshipContactBodyMethod):
            outcome (RecordEndUserHardshipContactBodyOutcome):
            summary (str):
            purpose (RecordEndUserHardshipContactBodyPurpose | Unset): `credit_action` is an attempt to contact them before
                you restrict, suspend or disconnect them. It is only for an arrangement that ended as `not_kept`, and needs
                `proposedAction`. Default: 'general'.
            proposed_action (None | RecordEndUserHardshipContactBodyProposedActionType1 |
                RecordEndUserHardshipContactBodyProposedActionType2Type1 |
                RecordEndUserHardshipContactBodyProposedActionType3Type1 | Unset): The action you told them you propose.
                Anything you sent in writing must have said so.
     """

    contacted_at: datetime.datetime
    method: RecordEndUserHardshipContactBodyMethod
    outcome: RecordEndUserHardshipContactBodyOutcome
    summary: str
    purpose: RecordEndUserHardshipContactBodyPurpose | Unset = 'general'
    proposed_action: None | RecordEndUserHardshipContactBodyProposedActionType1 | RecordEndUserHardshipContactBodyProposedActionType2Type1 | RecordEndUserHardshipContactBodyProposedActionType3Type1 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        contacted_at = self.contacted_at.isoformat()

        method: str = self.method

        outcome: str = self.outcome

        summary = self.summary

        purpose: str | Unset = UNSET
        if not isinstance(self.purpose, Unset):
            purpose = self.purpose


        proposed_action: None | str | Unset
        if isinstance(self.proposed_action, Unset):
            proposed_action = UNSET
        elif isinstance(self.proposed_action, str):
            proposed_action = self.proposed_action
        elif isinstance(self.proposed_action, str):
            proposed_action = self.proposed_action
        elif isinstance(self.proposed_action, str):
            proposed_action = self.proposed_action
        else:
            proposed_action = self.proposed_action


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "contactedAt": contacted_at,
            "method": method,
            "outcome": outcome,
            "summary": summary,
        })
        if purpose is not UNSET:
            field_dict["purpose"] = purpose
        if proposed_action is not UNSET:
            field_dict["proposedAction"] = proposed_action

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        contacted_at = datetime.datetime.fromisoformat(d.pop("contactedAt"))




        method = check_record_end_user_hardship_contact_body_method(d.pop("method"))




        outcome = check_record_end_user_hardship_contact_body_outcome(d.pop("outcome"))




        summary = d.pop("summary")

        _purpose = d.pop("purpose", UNSET)
        purpose: RecordEndUserHardshipContactBodyPurpose | Unset
        if isinstance(_purpose,  Unset):
            purpose = UNSET
        else:
            purpose = check_record_end_user_hardship_contact_body_purpose(_purpose)




        def _parse_proposed_action(data: object) -> None | RecordEndUserHardshipContactBodyProposedActionType1 | RecordEndUserHardshipContactBodyProposedActionType2Type1 | RecordEndUserHardshipContactBodyProposedActionType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                proposed_action_type_1 = check_record_end_user_hardship_contact_body_proposed_action_type_1(data)



                return proposed_action_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                proposed_action_type_2_type_1 = check_record_end_user_hardship_contact_body_proposed_action_type_2_type_1(data)



                return proposed_action_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                proposed_action_type_3_type_1 = check_record_end_user_hardship_contact_body_proposed_action_type_3_type_1(data)



                return proposed_action_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RecordEndUserHardshipContactBodyProposedActionType1 | RecordEndUserHardshipContactBodyProposedActionType2Type1 | RecordEndUserHardshipContactBodyProposedActionType3Type1 | Unset, data)

        proposed_action = _parse_proposed_action(d.pop("proposedAction", UNSET))


        record_end_user_hardship_contact_body = cls(
            contacted_at=contacted_at,
            method=method,
            outcome=outcome,
            summary=summary,
            purpose=purpose,
            proposed_action=proposed_action,
        )


        record_end_user_hardship_contact_body.additional_properties = d
        return record_end_user_hardship_contact_body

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
