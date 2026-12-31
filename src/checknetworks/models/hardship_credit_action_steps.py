from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.hardship_credit_action_steps_ground_type_1 import check_hardship_credit_action_steps_ground_type_1
from ..models.hardship_credit_action_steps_ground_type_1 import HardshipCreditActionStepsGroundType1
from ..models.hardship_credit_action_steps_ground_type_2_type_1 import check_hardship_credit_action_steps_ground_type_2_type_1
from ..models.hardship_credit_action_steps_ground_type_2_type_1 import HardshipCreditActionStepsGroundType2Type1
from ..models.hardship_credit_action_steps_ground_type_3_type_1 import check_hardship_credit_action_steps_ground_type_3_type_1
from ..models.hardship_credit_action_steps_ground_type_3_type_1 import HardshipCreditActionStepsGroundType3Type1
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.hardship_credit_action_steps_allowed_from import HardshipCreditActionStepsAllowedFrom
  from ..models.hardship_credit_action_steps_attempts import HardshipCreditActionStepsAttempts





T = TypeVar("T", bound="HardshipCreditActionSteps")



@_attrs_define
class HardshipCreditActionSteps:
    """ How far the steps before credit action have got, on an arrangement that ended as `not_kept`. Until they are done you
    can't restrict, suspend or disconnect the end user while they owe you.

        Attributes:
            held (bool | Unset): Whether no action at all may be taken yet.
            review_offered (bool | Unset): Whether you offered to review the arrangement. Record a contact with `purpose` as
                `review` or `missed_instalment`.
            attempts (HardshipCreditActionStepsAttempts | Unset): Your best run of `credit_action` contacts within 10 days.
                It needs 3 separate business days, 2 methods and 1 in writing.
            ground (HardshipCreditActionStepsGroundType1 | HardshipCreditActionStepsGroundType2Type1 |
                HardshipCreditActionStepsGroundType3Type1 | None | Unset): The reason you recorded for not needing the three
                attempts.
            ground_note (None | str | Unset):
            missing (list[str] | Unset): What is still to do, in order. Empty once a notice has been given.
            allowed_from (HardshipCreditActionStepsAllowedFrom | Unset): The first day each action you gave notice of may
                happen, by action. Example: {'suspension': '2027-02-16'}.
     """

    held: bool | Unset = UNSET
    review_offered: bool | Unset = UNSET
    attempts: HardshipCreditActionStepsAttempts | Unset = UNSET
    ground: HardshipCreditActionStepsGroundType1 | HardshipCreditActionStepsGroundType2Type1 | HardshipCreditActionStepsGroundType3Type1 | None | Unset = UNSET
    ground_note: None | str | Unset = UNSET
    missing: list[str] | Unset = UNSET
    allowed_from: HardshipCreditActionStepsAllowedFrom | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.hardship_credit_action_steps_allowed_from import HardshipCreditActionStepsAllowedFrom # noqa: PLC0415
        from ..models.hardship_credit_action_steps_attempts import HardshipCreditActionStepsAttempts # noqa: PLC0415
        held = self.held

        review_offered = self.review_offered

        attempts: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attempts, Unset):
            attempts = self.attempts.to_dict()

        ground: None | str | Unset
        if isinstance(self.ground, Unset):
            ground = UNSET
        elif isinstance(self.ground, str):
            ground = self.ground
        elif isinstance(self.ground, str):
            ground = self.ground
        elif isinstance(self.ground, str):
            ground = self.ground
        else:
            ground = self.ground

        ground_note: None | str | Unset
        if isinstance(self.ground_note, Unset):
            ground_note = UNSET
        else:
            ground_note = self.ground_note

        missing: list[str] | Unset = UNSET
        if not isinstance(self.missing, Unset):
            missing = self.missing



        allowed_from: dict[str, Any] | Unset = UNSET
        if not isinstance(self.allowed_from, Unset):
            allowed_from = self.allowed_from.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if held is not UNSET:
            field_dict["held"] = held
        if review_offered is not UNSET:
            field_dict["reviewOffered"] = review_offered
        if attempts is not UNSET:
            field_dict["attempts"] = attempts
        if ground is not UNSET:
            field_dict["ground"] = ground
        if ground_note is not UNSET:
            field_dict["groundNote"] = ground_note
        if missing is not UNSET:
            field_dict["missing"] = missing
        if allowed_from is not UNSET:
            field_dict["allowedFrom"] = allowed_from

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.hardship_credit_action_steps_allowed_from import HardshipCreditActionStepsAllowedFrom # noqa: PLC0415
        from ..models.hardship_credit_action_steps_attempts import HardshipCreditActionStepsAttempts # noqa: PLC0415
        d = dict(src_dict)
        held = d.pop("held", UNSET)

        review_offered = d.pop("reviewOffered", UNSET)

        _attempts = d.pop("attempts", UNSET)
        attempts: HardshipCreditActionStepsAttempts | Unset
        if isinstance(_attempts,  Unset):
            attempts = UNSET
        else:
            attempts = HardshipCreditActionStepsAttempts.from_dict(_attempts)




        def _parse_ground(data: object) -> HardshipCreditActionStepsGroundType1 | HardshipCreditActionStepsGroundType2Type1 | HardshipCreditActionStepsGroundType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ground_type_1 = check_hardship_credit_action_steps_ground_type_1(data)



                return ground_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ground_type_2_type_1 = check_hardship_credit_action_steps_ground_type_2_type_1(data)



                return ground_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ground_type_3_type_1 = check_hardship_credit_action_steps_ground_type_3_type_1(data)



                return ground_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(HardshipCreditActionStepsGroundType1 | HardshipCreditActionStepsGroundType2Type1 | HardshipCreditActionStepsGroundType3Type1 | None | Unset, data)

        ground = _parse_ground(d.pop("ground", UNSET))


        def _parse_ground_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ground_note = _parse_ground_note(d.pop("groundNote", UNSET))


        missing = cast(list[str], d.pop("missing", UNSET))


        _allowed_from = d.pop("allowedFrom", UNSET)
        allowed_from: HardshipCreditActionStepsAllowedFrom | Unset
        if isinstance(_allowed_from,  Unset):
            allowed_from = UNSET
        else:
            allowed_from = HardshipCreditActionStepsAllowedFrom.from_dict(_allowed_from)




        hardship_credit_action_steps = cls(
            held=held,
            review_offered=review_offered,
            attempts=attempts,
            ground=ground,
            ground_note=ground_note,
            missing=missing,
            allowed_from=allowed_from,
        )


        hardship_credit_action_steps.additional_properties = d
        return hardship_credit_action_steps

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
