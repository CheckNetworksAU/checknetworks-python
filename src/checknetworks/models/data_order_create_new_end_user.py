from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="DataOrderCreateNewEndUser")



@_attrs_define
class DataOrderCreateNewEndUser:
    """ Optional. A new end user to make and order for in this one call. Send it instead of `endUser`, never both. It takes
    the same fields and rules as creating an end user. We check both parts before we make anything. If we refuse the
    order, we do not keep the end user, and the answer is the order's 422. The end user's welcome email goes only once
    we accept the order. A retry with the same Idempotency-Key returns the same end user and order. The response's
    `endUser` is the new end user's number.

     """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        
        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        data_order_create_new_end_user = cls(
        )


        data_order_create_new_end_user.additional_properties = d
        return data_order_create_new_end_user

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
