from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.record_end_user_safety_credit_review_body_agreed_actions import check_record_end_user_safety_credit_review_body_agreed_actions
from ..models.record_end_user_safety_credit_review_body_agreed_actions import RecordEndUserSafetyCreditReviewBodyAgreedActions
from ..models.record_end_user_safety_credit_review_body_other_person_contributed import check_record_end_user_safety_credit_review_body_other_person_contributed
from ..models.record_end_user_safety_credit_review_body_other_person_contributed import RecordEndUserSafetyCreditReviewBodyOtherPersonContributed
from typing import cast






T = TypeVar("T", bound="RecordEndUserSafetyCreditReviewBody")



@_attrs_define
class RecordEndUserSafetyCreditReviewBody:
    """ 
        Attributes:
            impact (str): What reminders or a suspension could do to them, and what you decided. Never details of the
                violence.
            other_person_contributed (RecordEndUserSafetyCreditReviewBodyOtherPersonContributed): Whether another person
                contributed to the debt. `not_known` when you considered it and can't tell.
            agreed_actions (RecordEndUserSafetyCreditReviewBodyAgreedActions): What your records show about anything you
                agreed with them, such as a payment plan or an extension. If something wasn't done, do it before you record the
                review.
     """

    impact: str
    other_person_contributed: RecordEndUserSafetyCreditReviewBodyOtherPersonContributed
    agreed_actions: RecordEndUserSafetyCreditReviewBodyAgreedActions
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        impact = self.impact

        other_person_contributed: str = self.other_person_contributed

        agreed_actions: str = self.agreed_actions


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "impact": impact,
            "otherPersonContributed": other_person_contributed,
            "agreedActions": agreed_actions,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        impact = d.pop("impact")

        other_person_contributed = check_record_end_user_safety_credit_review_body_other_person_contributed(d.pop("otherPersonContributed"))




        agreed_actions = check_record_end_user_safety_credit_review_body_agreed_actions(d.pop("agreedActions"))




        record_end_user_safety_credit_review_body = cls(
            impact=impact,
            other_person_contributed=other_person_contributed,
            agreed_actions=agreed_actions,
        )


        record_end_user_safety_credit_review_body.additional_properties = d
        return record_end_user_safety_credit_review_body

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
