from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_data_order_timeslots_response_200_result_network import check_get_data_order_timeslots_response_200_result_network
from ..models.get_data_order_timeslots_response_200_result_network import GetDataOrderTimeslotsResponse200ResultNetwork
from typing import cast






T = TypeVar("T", bound="GetDataOrderTimeslotsResponse200Result")



@_attrs_define
class GetDataOrderTimeslotsResponse200Result:
    """ 
        Attributes:
            order_id (str):  Example: PND000000012345.
            network (GetDataOrderTimeslotsResponse200ResultNetwork):
            demand_type (str): The appointment type the order needs. Example: Standard Install.
            timeslots (Any): The network's own timeslot document.
     """

    order_id: str
    network: GetDataOrderTimeslotsResponse200ResultNetwork
    demand_type: str
    timeslots: Any
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        order_id = self.order_id

        network: str = self.network

        demand_type = self.demand_type

        timeslots = self.timeslots


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "orderId": order_id,
            "network": network,
            "demandType": demand_type,
            "timeslots": timeslots,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        order_id = d.pop("orderId")

        network = check_get_data_order_timeslots_response_200_result_network(d.pop("network"))




        demand_type = d.pop("demandType")

        timeslots = d.pop("timeslots")

        get_data_order_timeslots_response_200_result = cls(
            order_id=order_id,
            network=network,
            demand_type=demand_type,
            timeslots=timeslots,
        )


        get_data_order_timeslots_response_200_result.additional_properties = d
        return get_data_order_timeslots_response_200_result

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
