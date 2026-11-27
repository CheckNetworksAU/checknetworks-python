from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.close_end_user_hardship_body_status import check_close_end_user_hardship_body_status
from ..models.close_end_user_hardship_body_status import CloseEndUserHardshipBodyStatus
from typing import cast






T = TypeVar("T", bound="CloseEndUserHardshipBody")



@_attrs_define
class CloseEndUserHardshipBody:
    """ 
        Attributes:
            status (CloseEndUserHardshipBodyStatus):
     """

    status: CloseEndUserHardshipBodyStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status: str = self.status


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = check_close_end_user_hardship_body_status(d.pop("status"))




        close_end_user_hardship_body = cls(
            status=status,
        )


        close_end_user_hardship_body.additional_properties = d
        return close_end_user_hardship_body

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
