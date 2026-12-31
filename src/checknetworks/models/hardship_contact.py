from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.hardship_contact_method import check_hardship_contact_method
from ..models.hardship_contact_method import HardshipContactMethod
from ..models.hardship_contact_outcome import check_hardship_contact_outcome
from ..models.hardship_contact_outcome import HardshipContactOutcome
from ..models.hardship_contact_proposed_action_type_1 import check_hardship_contact_proposed_action_type_1
from ..models.hardship_contact_proposed_action_type_1 import HardshipContactProposedActionType1
from ..models.hardship_contact_proposed_action_type_2_type_1 import check_hardship_contact_proposed_action_type_2_type_1
from ..models.hardship_contact_proposed_action_type_2_type_1 import HardshipContactProposedActionType2Type1
from ..models.hardship_contact_proposed_action_type_3_type_1 import check_hardship_contact_proposed_action_type_3_type_1
from ..models.hardship_contact_proposed_action_type_3_type_1 import HardshipContactProposedActionType3Type1
from ..models.hardship_contact_purpose import check_hardship_contact_purpose
from ..models.hardship_contact_purpose import HardshipContactPurpose
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="HardshipContact")



@_attrs_define
class HardshipContact:
    """ A contact with an end user about their hardship case.

        Attributes:
            contacted_at (datetime.datetime):
            method (HardshipContactMethod):
            purpose (HardshipContactPurpose):
            outcome (HardshipContactOutcome): `reached` is that you spoke with them or they replied. `sent` is that you
                wrote and have no reply yet.
            summary (str): What was discussed or sent.
            proposed_action (HardshipContactProposedActionType1 | HardshipContactProposedActionType2Type1 |
                HardshipContactProposedActionType3Type1 | None | Unset): For a `credit_action` contact, the action you told them
                you propose.
     """

    contacted_at: datetime.datetime
    method: HardshipContactMethod
    purpose: HardshipContactPurpose
    outcome: HardshipContactOutcome
    summary: str
    proposed_action: HardshipContactProposedActionType1 | HardshipContactProposedActionType2Type1 | HardshipContactProposedActionType3Type1 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        contacted_at = self.contacted_at.isoformat()

        method: str = self.method

        purpose: str = self.purpose

        outcome: str = self.outcome

        summary = self.summary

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
            "purpose": purpose,
            "outcome": outcome,
            "summary": summary,
        })
        if proposed_action is not UNSET:
            field_dict["proposedAction"] = proposed_action

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        contacted_at = datetime.datetime.fromisoformat(d.pop("contactedAt"))




        method = check_hardship_contact_method(d.pop("method"))




        purpose = check_hardship_contact_purpose(d.pop("purpose"))




        outcome = check_hardship_contact_outcome(d.pop("outcome"))




        summary = d.pop("summary")

        def _parse_proposed_action(data: object) -> HardshipContactProposedActionType1 | HardshipContactProposedActionType2Type1 | HardshipContactProposedActionType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                proposed_action_type_1 = check_hardship_contact_proposed_action_type_1(data)



                return proposed_action_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                proposed_action_type_2_type_1 = check_hardship_contact_proposed_action_type_2_type_1(data)



                return proposed_action_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                proposed_action_type_3_type_1 = check_hardship_contact_proposed_action_type_3_type_1(data)



                return proposed_action_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(HardshipContactProposedActionType1 | HardshipContactProposedActionType2Type1 | HardshipContactProposedActionType3Type1 | None | Unset, data)

        proposed_action = _parse_proposed_action(d.pop("proposedAction", UNSET))


        hardship_contact = cls(
            contacted_at=contacted_at,
            method=method,
            purpose=purpose,
            outcome=outcome,
            summary=summary,
            proposed_action=proposed_action,
        )


        hardship_contact.additional_properties = d
        return hardship_contact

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
