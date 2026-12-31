from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.hardship_review_method import check_hardship_review_method
from ..models.hardship_review_method import HardshipReviewMethod
from ..models.hardship_review_outcome_type_1 import check_hardship_review_outcome_type_1
from ..models.hardship_review_outcome_type_1 import HardshipReviewOutcomeType1
from ..models.hardship_review_outcome_type_2_type_1 import check_hardship_review_outcome_type_2_type_1
from ..models.hardship_review_outcome_type_2_type_1 import HardshipReviewOutcomeType2Type1
from ..models.hardship_review_outcome_type_3_type_1 import check_hardship_review_outcome_type_3_type_1
from ..models.hardship_review_outcome_type_3_type_1 import HardshipReviewOutcomeType3Type1
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="HardshipReview")



@_attrs_define
class HardshipReview:
    """ A review of a hardship arrangement, after the end user said their circumstances changed.

        Attributes:
            requested_at (datetime.datetime | Unset):
            method (HardshipReviewMethod | Unset): How they asked.
            reason (None | str | Unset): What has changed for them.
            due_at (datetime.datetime | Unset): 5 business days after they told you, on your calendar.
            outcome (HardshipReviewOutcomeType1 | HardshipReviewOutcomeType2Type1 | HardshipReviewOutcomeType3Type1 | None |
                Unset): Null while the review is open. `kept` left the arrangement as it is. `varied` is that you offered new
                terms. `ended` is that the arrangement ended.
            outcome_note (None | str | Unset): The reason you gave for keeping it, which we tell the end user.
            outcome_at (datetime.datetime | None | Unset):
     """

    requested_at: datetime.datetime | Unset = UNSET
    method: HardshipReviewMethod | Unset = UNSET
    reason: None | str | Unset = UNSET
    due_at: datetime.datetime | Unset = UNSET
    outcome: HardshipReviewOutcomeType1 | HardshipReviewOutcomeType2Type1 | HardshipReviewOutcomeType3Type1 | None | Unset = UNSET
    outcome_note: None | str | Unset = UNSET
    outcome_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        requested_at: str | Unset = UNSET
        if not isinstance(self.requested_at, Unset):
            requested_at = self.requested_at.isoformat()

        method: str | Unset = UNSET
        if not isinstance(self.method, Unset):
            method = self.method


        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        due_at: str | Unset = UNSET
        if not isinstance(self.due_at, Unset):
            due_at = self.due_at.isoformat()

        outcome: None | str | Unset
        if isinstance(self.outcome, Unset):
            outcome = UNSET
        elif isinstance(self.outcome, str):
            outcome = self.outcome
        elif isinstance(self.outcome, str):
            outcome = self.outcome
        elif isinstance(self.outcome, str):
            outcome = self.outcome
        else:
            outcome = self.outcome

        outcome_note: None | str | Unset
        if isinstance(self.outcome_note, Unset):
            outcome_note = UNSET
        else:
            outcome_note = self.outcome_note

        outcome_at: None | str | Unset
        if isinstance(self.outcome_at, Unset):
            outcome_at = UNSET
        elif isinstance(self.outcome_at, datetime.datetime):
            outcome_at = self.outcome_at.isoformat()
        else:
            outcome_at = self.outcome_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if requested_at is not UNSET:
            field_dict["requestedAt"] = requested_at
        if method is not UNSET:
            field_dict["method"] = method
        if reason is not UNSET:
            field_dict["reason"] = reason
        if due_at is not UNSET:
            field_dict["dueAt"] = due_at
        if outcome is not UNSET:
            field_dict["outcome"] = outcome
        if outcome_note is not UNSET:
            field_dict["outcomeNote"] = outcome_note
        if outcome_at is not UNSET:
            field_dict["outcomeAt"] = outcome_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _requested_at = d.pop("requestedAt", UNSET)
        requested_at: datetime.datetime | Unset
        if isinstance(_requested_at,  Unset):
            requested_at = UNSET
        else:
            requested_at = datetime.datetime.fromisoformat(_requested_at)




        _method = d.pop("method", UNSET)
        method: HardshipReviewMethod | Unset
        if isinstance(_method,  Unset):
            method = UNSET
        else:
            method = check_hardship_review_method(_method)




        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        _due_at = d.pop("dueAt", UNSET)
        due_at: datetime.datetime | Unset
        if isinstance(_due_at,  Unset):
            due_at = UNSET
        else:
            due_at = datetime.datetime.fromisoformat(_due_at)




        def _parse_outcome(data: object) -> HardshipReviewOutcomeType1 | HardshipReviewOutcomeType2Type1 | HardshipReviewOutcomeType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_1 = check_hardship_review_outcome_type_1(data)



                return outcome_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_2_type_1 = check_hardship_review_outcome_type_2_type_1(data)



                return outcome_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_3_type_1 = check_hardship_review_outcome_type_3_type_1(data)



                return outcome_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(HardshipReviewOutcomeType1 | HardshipReviewOutcomeType2Type1 | HardshipReviewOutcomeType3Type1 | None | Unset, data)

        outcome = _parse_outcome(d.pop("outcome", UNSET))


        def _parse_outcome_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        outcome_note = _parse_outcome_note(d.pop("outcomeNote", UNSET))


        def _parse_outcome_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_at_type_0 = datetime.datetime.fromisoformat(data)



                return outcome_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        outcome_at = _parse_outcome_at(d.pop("outcomeAt", UNSET))


        hardship_review = cls(
            requested_at=requested_at,
            method=method,
            reason=reason,
            due_at=due_at,
            outcome=outcome,
            outcome_note=outcome_note,
            outcome_at=outcome_at,
        )


        hardship_review.additional_properties = d
        return hardship_review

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
