from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_data_pois_response_200_results_item_network_type_1 import check_get_data_pois_response_200_results_item_network_type_1
from ..models.get_data_pois_response_200_results_item_network_type_1 import GetDataPoisResponse200ResultsItemNetworkType1
from ..models.get_data_pois_response_200_results_item_network_type_2_type_1 import check_get_data_pois_response_200_results_item_network_type_2_type_1
from ..models.get_data_pois_response_200_results_item_network_type_2_type_1 import GetDataPoisResponse200ResultsItemNetworkType2Type1
from ..models.get_data_pois_response_200_results_item_network_type_3_type_1 import check_get_data_pois_response_200_results_item_network_type_3_type_1
from ..models.get_data_pois_response_200_results_item_network_type_3_type_1 import GetDataPoisResponse200ResultsItemNetworkType3Type1
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GetDataPoisResponse200ResultsItem")



@_attrs_define
class GetDataPoisResponse200ResultsItem:
    """ 
        Attributes:
            code (str): The POI's code, as NBN names it (`4IPS`), or `OPC-<state>` for Opticomm. Example: 4IPS.
            name (str):  Example: Ipswich.
            network (GetDataPoisResponse200ResultsItemNetworkType1 | GetDataPoisResponse200ResultsItemNetworkType2Type1 |
                GetDataPoisResponse200ResultsItemNetworkType3Type1 | None):
            live_services (int): How many of your data services are live at this POI.
            state (None | str | Unset):  Example: QLD.
     """

    code: str
    name: str
    network: GetDataPoisResponse200ResultsItemNetworkType1 | GetDataPoisResponse200ResultsItemNetworkType2Type1 | GetDataPoisResponse200ResultsItemNetworkType3Type1 | None
    live_services: int
    state: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        code = self.code

        name = self.name

        network: None | str
        if isinstance(self.network, str):
            network = self.network
        elif isinstance(self.network, str):
            network = self.network
        elif isinstance(self.network, str):
            network = self.network
        else:
            network = self.network

        live_services = self.live_services

        state: None | str | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        else:
            state = self.state


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "code": code,
            "name": name,
            "network": network,
            "liveServices": live_services,
        })
        if state is not UNSET:
            field_dict["state"] = state

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code")

        name = d.pop("name")

        def _parse_network(data: object) -> GetDataPoisResponse200ResultsItemNetworkType1 | GetDataPoisResponse200ResultsItemNetworkType2Type1 | GetDataPoisResponse200ResultsItemNetworkType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                network_type_1 = check_get_data_pois_response_200_results_item_network_type_1(data)



                return network_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                network_type_2_type_1 = check_get_data_pois_response_200_results_item_network_type_2_type_1(data)



                return network_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                network_type_3_type_1 = check_get_data_pois_response_200_results_item_network_type_3_type_1(data)



                return network_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetDataPoisResponse200ResultsItemNetworkType1 | GetDataPoisResponse200ResultsItemNetworkType2Type1 | GetDataPoisResponse200ResultsItemNetworkType3Type1 | None, data)

        network = _parse_network(d.pop("network"))


        live_services = d.pop("liveServices")

        def _parse_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        state = _parse_state(d.pop("state", UNSET))


        get_data_pois_response_200_results_item = cls(
            code=code,
            name=name,
            network=network,
            live_services=live_services,
            state=state,
        )


        get_data_pois_response_200_results_item.additional_properties = d
        return get_data_pois_response_200_results_item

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
