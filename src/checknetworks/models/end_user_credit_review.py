from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_credit_review_agreed_actions import check_end_user_credit_review_agreed_actions
from ..models.end_user_credit_review_agreed_actions import EndUserCreditReviewAgreedActions
from ..models.end_user_credit_review_other_person_contributed import check_end_user_credit_review_other_person_contributed
from ..models.end_user_credit_review_other_person_contributed import EndUserCreditReviewOtherPersonContributed
from typing import cast
import datetime






T = TypeVar("T", bound="EndUserCreditReview")



@_attrs_define
class EndUserCreditReview:
    """ A review you made before credit action on an affected person (F2025L00664, s13(6)).

        Attributes:
            reviewed_at (datetime.datetime):
            reviewed_by (None | str): The portal user who recorded it. Null when recorded by API. The audit log names the
                key.
            impact (str): What you said the impact on them could be.
            other_person_contributed (EndUserCreditReviewOtherPersonContributed): Whether another person contributed to the
                debt.
            agreed_actions (EndUserCreditReviewAgreedActions): What your records showed about anything you had agreed with
                them.
            invoices (list[str]): The numbers of the overdue invoices it covered.
     """

    reviewed_at: datetime.datetime
    reviewed_by: None | str
    impact: str
    other_person_contributed: EndUserCreditReviewOtherPersonContributed
    agreed_actions: EndUserCreditReviewAgreedActions
    invoices: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        reviewed_at = self.reviewed_at.isoformat()

        reviewed_by: None | str
        reviewed_by = self.reviewed_by

        impact = self.impact

        other_person_contributed: str = self.other_person_contributed

        agreed_actions: str = self.agreed_actions

        invoices = self.invoices




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "reviewedAt": reviewed_at,
            "reviewedBy": reviewed_by,
            "impact": impact,
            "otherPersonContributed": other_person_contributed,
            "agreedActions": agreed_actions,
            "invoices": invoices,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reviewed_at = datetime.datetime.fromisoformat(d.pop("reviewedAt"))




        def _parse_reviewed_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reviewed_by = _parse_reviewed_by(d.pop("reviewedBy"))


        impact = d.pop("impact")

        other_person_contributed = check_end_user_credit_review_other_person_contributed(d.pop("otherPersonContributed"))




        agreed_actions = check_end_user_credit_review_agreed_actions(d.pop("agreedActions"))




        invoices = cast(list[str], d.pop("invoices"))


        end_user_credit_review = cls(
            reviewed_at=reviewed_at,
            reviewed_by=reviewed_by,
            impact=impact,
            other_person_contributed=other_person_contributed,
            agreed_actions=agreed_actions,
            invoices=invoices,
        )


        end_user_credit_review.additional_properties = d
        return end_user_credit_review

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
