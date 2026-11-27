from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="PatchDataDelayedOrderSubmitResponse200Result")



@_attrs_define
class PatchDataDelayedOrderSubmitResponse200Result:
    """ The submission outcome. The order now has its carrier order id. It also appears with that carrier's orders, for
    Opticomm at /opticomm/productOrders.

        Attributes:
            success (bool | Unset):
            id (str | Unset): The carrier order id assigned. Example: OPO000000000000.
            message (str | Unset):
     """

    success: bool | Unset = UNSET
    id: str | Unset = UNSET
    message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        success = self.success

        id = self.id

        message = self.message


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if success is not UNSET:
            field_dict["success"] = success
        if id is not UNSET:
            field_dict["id"] = id
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        success = d.pop("success", UNSET)

        id = d.pop("id", UNSET)

        message = d.pop("message", UNSET)

        patch_data_delayed_order_submit_response_200_result = cls(
            success=success,
            id=id,
            message=message,
        )


        patch_data_delayed_order_submit_response_200_result.additional_properties = d
        return patch_data_delayed_order_submit_response_200_result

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
