from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="GetAccountSummaryResponse200ResultDataServicesByNetworkAndStateItem")



@_attrs_define
class GetAccountSummaryResponse200ResultDataServicesByNetworkAndStateItem:
    """ 
        Attributes:
            network (str):  Example: nbn.
            state (str):  Example: live.
            count (int):
     """

    network: str
    state: str
    count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        network = self.network

        state = self.state

        count = self.count


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "network": network,
            "state": state,
            "count": count,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        network = d.pop("network")

        state = d.pop("state")

        count = d.pop("count")

        get_account_summary_response_200_result_data_services_by_network_and_state_item = cls(
            network=network,
            state=state,
            count=count,
        )


        get_account_summary_response_200_result_data_services_by_network_and_state_item.additional_properties = d
        return get_account_summary_response_200_result_data_services_by_network_and_state_item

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
