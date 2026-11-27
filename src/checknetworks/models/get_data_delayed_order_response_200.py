from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.data_delayed_order import DataDelayedOrder





T = TypeVar("T", bound="GetDataDelayedOrderResponse200")



@_attrs_define
class GetDataDelayedOrderResponse200:
    """ 
        Attributes:
            result (DataDelayedOrder): A held (Delayed) order in full. It has the fields you sent when you created it, plus
                the scheduled submission time. We hold the order ourselves. Nothing has gone to any carrier. That is why the
                reference is a Check Networks pending reference and not a carrier order id.
     """

    result: DataDelayedOrder
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.data_delayed_order import DataDelayedOrder # noqa: PLC0415
        result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_delayed_order import DataDelayedOrder # noqa: PLC0415
        d = dict(src_dict)
        result = DataDelayedOrder.from_dict(d.pop("result"))




        get_data_delayed_order_response_200 = cls(
            result=result,
        )


        get_data_delayed_order_response_200.additional_properties = d
        return get_data_delayed_order_response_200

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
