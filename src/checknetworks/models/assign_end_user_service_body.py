from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.assign_end_user_service_body_kind import AssignEndUserServiceBodyKind
from ..models.assign_end_user_service_body_kind import check_assign_end_user_service_body_kind
from typing import cast






T = TypeVar("T", bound="AssignEndUserServiceBody")



@_attrs_define
class AssignEndUserServiceBody:
    """ 
        Attributes:
            kind (AssignEndUserServiceBodyKind):
            reference (str): A data service's service reference, a trunk's or Residential Line's SIP username, or a number.
                Example: AVC000123456789.
     """

    kind: AssignEndUserServiceBodyKind
    reference: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        reference = self.reference


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "kind": kind,
            "reference": reference,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = check_assign_end_user_service_body_kind(d.pop("kind"))




        reference = d.pop("reference")

        assign_end_user_service_body = cls(
            kind=kind,
            reference=reference,
        )


        assign_end_user_service_body.additional_properties = d
        return assign_end_user_service_body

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
