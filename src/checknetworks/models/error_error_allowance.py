from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="ErrorErrorAllowance")



@_attrs_define
class ErrorErrorAllowance:
    """ On a `rate_limited` error from `POST /numbers/lookup`, the account's daily number lookup allowance. It says how many
    lookups the account is allowed, how many it used today, and how many the refused batch asked for. It resets at
    midnight Brisbane time. `Retry-After` gives the seconds until then. Absent on every other error.

        Attributes:
            used (int):  Example: 990.
            limit (int):  Example: 1000.
            requested (int):  Example: 25.
     """

    used: int
    limit: int
    requested: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        used = self.used

        limit = self.limit

        requested = self.requested


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "used": used,
            "limit": limit,
            "requested": requested,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        used = d.pop("used")

        limit = d.pop("limit")

        requested = d.pop("requested")

        error_error_allowance = cls(
            used=used,
            limit=limit,
            requested=requested,
        )


        error_error_allowance.additional_properties = d
        return error_error_allowance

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
