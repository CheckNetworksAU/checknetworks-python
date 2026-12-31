from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.hardship_discussion_outcome_type_1 import check_hardship_discussion_outcome_type_1
from ..models.hardship_discussion_outcome_type_1 import HardshipDiscussionOutcomeType1
from ..models.hardship_discussion_outcome_type_2_type_1 import check_hardship_discussion_outcome_type_2_type_1
from ..models.hardship_discussion_outcome_type_2_type_1 import HardshipDiscussionOutcomeType2Type1
from ..models.hardship_discussion_outcome_type_3_type_1 import check_hardship_discussion_outcome_type_3_type_1
from ..models.hardship_discussion_outcome_type_3_type_1 import HardshipDiscussionOutcomeType3Type1
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="HardshipDiscussion")



@_attrs_define
class HardshipDiscussion:
    """ A time you were discussing financial hardship options with an end user, before any hardship case.

        Attributes:
            started_at (datetime.datetime):
            note (None | str): The note you gave when it started.
            ended_at (datetime.datetime | None): When it ended. Null while it is open.
            outcome (HardshipDiscussionOutcomeType1 | HardshipDiscussionOutcomeType2Type1 |
                HardshipDiscussionOutcomeType3Type1 | None): `caseOpened` when a hardship case was opened for them. `closed`
                when you closed it with a note. Null while it is open.
            closing_note (None | str): The note you closed it with.
            case_id (None | UUID): The `id` of the hardship case that ended it.
     """

    started_at: datetime.datetime
    note: None | str
    ended_at: datetime.datetime | None
    outcome: HardshipDiscussionOutcomeType1 | HardshipDiscussionOutcomeType2Type1 | HardshipDiscussionOutcomeType3Type1 | None
    closing_note: None | str
    case_id: None | UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        started_at = self.started_at.isoformat()

        note: None | str
        note = self.note

        ended_at: None | str
        if isinstance(self.ended_at, datetime.datetime):
            ended_at = self.ended_at.isoformat()
        else:
            ended_at = self.ended_at

        outcome: None | str
        if isinstance(self.outcome, str):
            outcome = self.outcome
        elif isinstance(self.outcome, str):
            outcome = self.outcome
        elif isinstance(self.outcome, str):
            outcome = self.outcome
        else:
            outcome = self.outcome

        closing_note: None | str
        closing_note = self.closing_note

        case_id: None | str
        if isinstance(self.case_id, UUID):
            case_id = str(self.case_id)
        else:
            case_id = self.case_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "startedAt": started_at,
            "note": note,
            "endedAt": ended_at,
            "outcome": outcome,
            "closingNote": closing_note,
            "caseId": case_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        started_at = datetime.datetime.fromisoformat(d.pop("startedAt"))




        def _parse_note(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        note = _parse_note(d.pop("note"))


        def _parse_ended_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ended_at_type_0 = datetime.datetime.fromisoformat(data)



                return ended_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        ended_at = _parse_ended_at(d.pop("endedAt"))


        def _parse_outcome(data: object) -> HardshipDiscussionOutcomeType1 | HardshipDiscussionOutcomeType2Type1 | HardshipDiscussionOutcomeType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_1 = check_hardship_discussion_outcome_type_1(data)



                return outcome_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_2_type_1 = check_hardship_discussion_outcome_type_2_type_1(data)



                return outcome_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_3_type_1 = check_hardship_discussion_outcome_type_3_type_1(data)



                return outcome_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(HardshipDiscussionOutcomeType1 | HardshipDiscussionOutcomeType2Type1 | HardshipDiscussionOutcomeType3Type1 | None, data)

        outcome = _parse_outcome(d.pop("outcome"))


        def _parse_closing_note(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        closing_note = _parse_closing_note(d.pop("closingNote"))


        def _parse_case_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                case_id_type_0 = UUID(data)



                return case_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        case_id = _parse_case_id(d.pop("caseId"))


        hardship_discussion = cls(
            started_at=started_at,
            note=note,
            ended_at=ended_at,
            outcome=outcome,
            closing_note=closing_note,
            case_id=case_id,
        )


        hardship_discussion.additional_properties = d
        return hardship_discussion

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
