from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="ResetSandboxResponse200Result")



@_attrs_define
class ResetSandboxResponse200Result:
    """ 
        Attributes:
            reset_at (datetime.datetime):
            resets_per_day (int): How many resets are allowed in any 24 hours. Example: 3.
     """

    reset_at: datetime.datetime
    resets_per_day: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        reset_at = self.reset_at.isoformat()

        resets_per_day = self.resets_per_day


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "resetAt": reset_at,
            "resetsPerDay": resets_per_day,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reset_at = datetime.datetime.fromisoformat(d.pop("resetAt"))




        resets_per_day = d.pop("resetsPerDay")

        reset_sandbox_response_200_result = cls(
            reset_at=reset_at,
            resets_per_day=resets_per_day,
        )


        reset_sandbox_response_200_result.additional_properties = d
        return reset_sandbox_response_200_result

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
