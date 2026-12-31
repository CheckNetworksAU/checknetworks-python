from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="HardshipCreditActionStepsAttempts")



@_attrs_define
class HardshipCreditActionStepsAttempts:
    """ Your best run of `credit_action` contacts within 10 days. It needs 3 separate business days, 2 methods and 1 in
    writing.

        Attributes:
            days (int | Unset):
            methods (int | Unset):
            written (bool | Unset):
     """

    days: int | Unset = UNSET
    methods: int | Unset = UNSET
    written: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        days = self.days

        methods = self.methods

        written = self.written


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if days is not UNSET:
            field_dict["days"] = days
        if methods is not UNSET:
            field_dict["methods"] = methods
        if written is not UNSET:
            field_dict["written"] = written

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        days = d.pop("days", UNSET)

        methods = d.pop("methods", UNSET)

        written = d.pop("written", UNSET)

        hardship_credit_action_steps_attempts = cls(
            days=days,
            methods=methods,
            written=written,
        )


        hardship_credit_action_steps_attempts.additional_properties = d
        return hardship_credit_action_steps_attempts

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
