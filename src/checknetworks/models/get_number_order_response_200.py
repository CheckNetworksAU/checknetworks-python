from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.number_order import NumberOrder





T = TypeVar("T", bound="GetNumberOrderResponse200")



@_attrs_define
class GetNumberOrderResponse200:
    """ 
        Attributes:
            result (NumberOrder): A number order. We accept an order before it is done. It starts `pending`. We allocate and
                route the numbers in the background, usually within a minute. The order then ends `completed` with its numbers,
                or `failed` with `error`. An order inside a bundle is a `draft`, holding nothing, until the bundle is released.
     """

    result: NumberOrder
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.number_order import NumberOrder # noqa: PLC0415
        result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.number_order import NumberOrder # noqa: PLC0415
        d = dict(src_dict)
        result = NumberOrder.from_dict(d.pop("result"))




        get_number_order_response_200 = cls(
            result=result,
        )


        get_number_order_response_200.additional_properties = d
        return get_number_order_response_200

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
