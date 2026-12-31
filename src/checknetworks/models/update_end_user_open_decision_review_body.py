from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_end_user_open_decision_review_body_outcome import check_update_end_user_open_decision_review_body_outcome
from ..models.update_end_user_open_decision_review_body_outcome import UpdateEndUserOpenDecisionReviewBodyOutcome
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="UpdateEndUserOpenDecisionReviewBody")



@_attrs_define
class UpdateEndUserOpenDecisionReviewBody:
    """ 
        Attributes:
            complete_by (datetime.date | Unset): The new day. Not in the past.
            outcome (UpdateEndUserOpenDecisionReviewBodyOutcome | Unset):  Example: upheld.
            note (str | Unset): Why. Sent to the end user. Required with `outcome`.
     """

    complete_by: datetime.date | Unset = UNSET
    outcome: UpdateEndUserOpenDecisionReviewBodyOutcome | Unset = UNSET
    note: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        complete_by: str | Unset = UNSET
        if not isinstance(self.complete_by, Unset):
            complete_by = self.complete_by.isoformat()

        outcome: str | Unset = UNSET
        if not isinstance(self.outcome, Unset):
            outcome = self.outcome


        note = self.note


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if complete_by is not UNSET:
            field_dict["completeBy"] = complete_by
        if outcome is not UNSET:
            field_dict["outcome"] = outcome
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _complete_by = d.pop("completeBy", UNSET)
        complete_by: datetime.date | Unset
        if isinstance(_complete_by,  Unset):
            complete_by = UNSET
        else:
            complete_by = datetime.date.fromisoformat(_complete_by)




        _outcome = d.pop("outcome", UNSET)
        outcome: UpdateEndUserOpenDecisionReviewBodyOutcome | Unset
        if isinstance(_outcome,  Unset):
            outcome = UNSET
        else:
            outcome = check_update_end_user_open_decision_review_body_outcome(_outcome)




        note = d.pop("note", UNSET)

        update_end_user_open_decision_review_body = cls(
            complete_by=complete_by,
            outcome=outcome,
            note=note,
        )


        update_end_user_open_decision_review_body.additional_properties = d
        return update_end_user_open_decision_review_body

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
