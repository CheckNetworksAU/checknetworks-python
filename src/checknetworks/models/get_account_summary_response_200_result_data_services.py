from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.get_account_summary_response_200_result_data_services_by_network_and_state_item import GetAccountSummaryResponse200ResultDataServicesByNetworkAndStateItem





T = TypeVar("T", bound="GetAccountSummaryResponse200ResultDataServices")



@_attrs_define
class GetAccountSummaryResponse200ResultDataServices:
    """ 
        Attributes:
            total (int):
            by_network_and_state (list[GetAccountSummaryResponse200ResultDataServicesByNetworkAndStateItem]): Your data
                services counted by network and state, largest first.
     """

    total: int
    by_network_and_state: list[GetAccountSummaryResponse200ResultDataServicesByNetworkAndStateItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_account_summary_response_200_result_data_services_by_network_and_state_item import GetAccountSummaryResponse200ResultDataServicesByNetworkAndStateItem # noqa: PLC0415
        total = self.total

        by_network_and_state = []
        for by_network_and_state_item_data in self.by_network_and_state:
            by_network_and_state_item = by_network_and_state_item_data.to_dict()
            by_network_and_state.append(by_network_and_state_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "total": total,
            "byNetworkAndState": by_network_and_state,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_account_summary_response_200_result_data_services_by_network_and_state_item import GetAccountSummaryResponse200ResultDataServicesByNetworkAndStateItem # noqa: PLC0415
        d = dict(src_dict)
        total = d.pop("total")

        by_network_and_state = []
        _by_network_and_state = d.pop("byNetworkAndState")
        for by_network_and_state_item_data in (_by_network_and_state):
            by_network_and_state_item = GetAccountSummaryResponse200ResultDataServicesByNetworkAndStateItem.from_dict(by_network_and_state_item_data)



            by_network_and_state.append(by_network_and_state_item)


        get_account_summary_response_200_result_data_services = cls(
            total=total,
            by_network_and_state=by_network_and_state,
        )


        get_account_summary_response_200_result_data_services.additional_properties = d
        return get_account_summary_response_200_result_data_services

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
