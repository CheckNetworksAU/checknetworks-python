from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_residential_line_body_plan import check_update_residential_line_body_plan
from ..models.update_residential_line_body_plan import UpdateResidentialLineBodyPlan
from typing import cast






T = TypeVar("T", bound="UpdateResidentialLineBody")



@_attrs_define
class UpdateResidentialLineBody:
    """ 
        Attributes:
            plan (UpdateResidentialLineBodyPlan):
     """

    plan: UpdateResidentialLineBodyPlan
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        plan: str = self.plan


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "plan": plan,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        plan = check_update_residential_line_body_plan(d.pop("plan"))




        update_residential_line_body = cls(
            plan=plan,
        )


        update_residential_line_body.additional_properties = d
        return update_residential_line_body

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
