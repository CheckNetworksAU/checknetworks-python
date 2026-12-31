from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_decision_review_about import check_end_user_decision_review_about
from ..models.end_user_decision_review_about import EndUserDecisionReviewAbout
from ..models.end_user_decision_review_outcome_type_1 import check_end_user_decision_review_outcome_type_1
from ..models.end_user_decision_review_outcome_type_1 import EndUserDecisionReviewOutcomeType1
from ..models.end_user_decision_review_outcome_type_2_type_1 import check_end_user_decision_review_outcome_type_2_type_1
from ..models.end_user_decision_review_outcome_type_2_type_1 import EndUserDecisionReviewOutcomeType2Type1
from ..models.end_user_decision_review_outcome_type_3_type_1 import check_end_user_decision_review_outcome_type_3_type_1
from ..models.end_user_decision_review_outcome_type_3_type_1 import EndUserDecisionReviewOutcomeType3Type1
from ..models.end_user_decision_review_source import check_end_user_decision_review_source
from ..models.end_user_decision_review_source import EndUserDecisionReviewSource
from ..models.end_user_decision_review_status import check_end_user_decision_review_status
from ..models.end_user_decision_review_status import EndUserDecisionReviewStatus
from typing import cast
import datetime






T = TypeVar("T", bound="EndUserDecisionReview")



@_attrs_define
class EndUserDecisionReview:
    """ A review of a suspension, or of the notice before one, that an end user asked for.

        Attributes:
            status (EndUserDecisionReviewStatus):
            about (EndUserDecisionReviewAbout): `suspension` when they were suspended when they asked, `notice` when they
                were not.
            source (EndUserDecisionReviewSource): `portal` from their portal, `link` from the link in their notice,
                `wholesaler` when you recorded it.
            asked_how (None | str): How they asked you. Null unless you recorded it. Example: By phone.
            asked_on (datetime.date):  Example: 2026-03-02.
            reason (None | str): What they asked you to consider.
            complete_by (datetime.date): The day you will finish the review by. Example: 2026-03-09.
            end_user_told_date (bool): Whether we emailed them `completeBy`. When `false`, tell them yourself.
            outcome (EndUserDecisionReviewOutcomeType1 | EndUserDecisionReviewOutcomeType2Type1 |
                EndUserDecisionReviewOutcomeType3Type1 | None): `upheld` when your decision stands, `overturned` when you
                changed it. Null while open.
            note (None | str): What you told them with the outcome.
            completed_at (datetime.datetime | None):
            end_user_told_outcome (bool | None): Whether we emailed them the outcome. When `false`, tell them yourself, with
                how to make a complaint. Null while open.
     """

    status: EndUserDecisionReviewStatus
    about: EndUserDecisionReviewAbout
    source: EndUserDecisionReviewSource
    asked_how: None | str
    asked_on: datetime.date
    reason: None | str
    complete_by: datetime.date
    end_user_told_date: bool
    outcome: EndUserDecisionReviewOutcomeType1 | EndUserDecisionReviewOutcomeType2Type1 | EndUserDecisionReviewOutcomeType3Type1 | None
    note: None | str
    completed_at: datetime.datetime | None
    end_user_told_outcome: bool | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status: str = self.status

        about: str = self.about

        source: str = self.source

        asked_how: None | str
        asked_how = self.asked_how

        asked_on = self.asked_on.isoformat()

        reason: None | str
        reason = self.reason

        complete_by = self.complete_by.isoformat()

        end_user_told_date = self.end_user_told_date

        outcome: None | str
        if isinstance(self.outcome, str):
            outcome = self.outcome
        elif isinstance(self.outcome, str):
            outcome = self.outcome
        elif isinstance(self.outcome, str):
            outcome = self.outcome
        else:
            outcome = self.outcome

        note: None | str
        note = self.note

        completed_at: None | str
        if isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        end_user_told_outcome: bool | None
        end_user_told_outcome = self.end_user_told_outcome


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
            "about": about,
            "source": source,
            "askedHow": asked_how,
            "askedOn": asked_on,
            "reason": reason,
            "completeBy": complete_by,
            "endUserToldDate": end_user_told_date,
            "outcome": outcome,
            "note": note,
            "completedAt": completed_at,
            "endUserToldOutcome": end_user_told_outcome,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = check_end_user_decision_review_status(d.pop("status"))




        about = check_end_user_decision_review_about(d.pop("about"))




        source = check_end_user_decision_review_source(d.pop("source"))




        def _parse_asked_how(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        asked_how = _parse_asked_how(d.pop("askedHow"))


        asked_on = datetime.date.fromisoformat(d.pop("askedOn"))




        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))


        complete_by = datetime.date.fromisoformat(d.pop("completeBy"))




        end_user_told_date = d.pop("endUserToldDate")

        def _parse_outcome(data: object) -> EndUserDecisionReviewOutcomeType1 | EndUserDecisionReviewOutcomeType2Type1 | EndUserDecisionReviewOutcomeType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_1 = check_end_user_decision_review_outcome_type_1(data)



                return outcome_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_2_type_1 = check_end_user_decision_review_outcome_type_2_type_1(data)



                return outcome_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_3_type_1 = check_end_user_decision_review_outcome_type_3_type_1(data)



                return outcome_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserDecisionReviewOutcomeType1 | EndUserDecisionReviewOutcomeType2Type1 | EndUserDecisionReviewOutcomeType3Type1 | None, data)

        outcome = _parse_outcome(d.pop("outcome"))


        def _parse_note(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        note = _parse_note(d.pop("note"))


        def _parse_completed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)



                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        completed_at = _parse_completed_at(d.pop("completedAt"))


        def _parse_end_user_told_outcome(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        end_user_told_outcome = _parse_end_user_told_outcome(d.pop("endUserToldOutcome"))


        end_user_decision_review = cls(
            status=status,
            about=about,
            source=source,
            asked_how=asked_how,
            asked_on=asked_on,
            reason=reason,
            complete_by=complete_by,
            end_user_told_date=end_user_told_date,
            outcome=outcome,
            note=note,
            completed_at=completed_at,
            end_user_told_outcome=end_user_told_outcome,
        )


        end_user_decision_review.additional_properties = d
        return end_user_decision_review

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
