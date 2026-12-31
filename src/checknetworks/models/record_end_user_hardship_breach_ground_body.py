from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.record_end_user_hardship_breach_ground_body_ground import check_record_end_user_hardship_breach_ground_body_ground
from ..models.record_end_user_hardship_breach_ground_body_ground import RecordEndUserHardshipBreachGroundBodyGround
from typing import cast






T = TypeVar("T", bound="RecordEndUserHardshipBreachGroundBody")



@_attrs_define
class RecordEndUserHardshipBreachGroundBody:
    """ 
        Attributes:
            ground (RecordEndUserHardshipBreachGroundBodyGround): `customer_contacted` is that they contacted you to discuss
                how to pay. `unable_or_unwilling` is that you have a genuine reason to believe they can't or won't pay, and must
                stop the debt growing. `customer_agrees` is that they agree the arrangement can't be completed.
            note (str): What happened, or why you believe it.
     """

    ground: RecordEndUserHardshipBreachGroundBodyGround
    note: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        ground: str = self.ground

        note = self.note


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "ground": ground,
            "note": note,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ground = check_record_end_user_hardship_breach_ground_body_ground(d.pop("ground"))




        note = d.pop("note")

        record_end_user_hardship_breach_ground_body = cls(
            ground=ground,
            note=note,
        )


        record_end_user_hardship_breach_ground_body.additional_properties = d
        return record_end_user_hardship_breach_ground_body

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
