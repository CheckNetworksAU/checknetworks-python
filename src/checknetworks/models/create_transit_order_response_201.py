from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.transit_order import TransitOrder





T = TypeVar("T", bound="CreateTransitOrderResponse201")



@_attrs_define
class CreateTransitOrderResponse201:
    """ 
        Attributes:
            result (TransitOrder): An IP transit order. We build it as soon as it is placed: we check it, assign the
                addressing and set up our side. `service` names the service it became once it is set up. It then waits for you
                to connect.
     """

    result: TransitOrder
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.transit_order import TransitOrder # noqa: PLC0415
        result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.transit_order import TransitOrder # noqa: PLC0415
        d = dict(src_dict)
        result = TransitOrder.from_dict(d.pop("result"))




        create_transit_order_response_201 = cls(
            result=result,
        )


        create_transit_order_response_201.additional_properties = d
        return create_transit_order_response_201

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
