from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.router_template_wifi_securities_offered_item import check_router_template_wifi_securities_offered_item
from ..models.router_template_wifi_securities_offered_item import RouterTemplateWifiSecuritiesOfferedItem
from ..models.router_template_wifi_security import check_router_template_wifi_security
from ..models.router_template_wifi_security import RouterTemplateWifiSecurity
from typing import cast

if TYPE_CHECKING:
  from ..models.managed_router_model import ManagedRouterModel





T = TypeVar("T", bound="PutDataRouterTemplateResponse200Result")



@_attrs_define
class PutDataRouterTemplateResponse200Result:
    """ 
        Attributes:
            model (ManagedRouterModel): A router model we manage.
            wifi_securities_offered (list[RouterTemplateWifiSecuritiesOfferedItem]): What `wifiSecurity` can be on this
                model.
            wifi_name_prefix (str): How each service's Wi-Fi name starts. Example: WiFi-.
            wifi_security (RouterTemplateWifiSecurity):  Example: wpa2_wpa3.
            lan_address (str): The router's own address inside the premises. Its network is a `/24`. Example: 192.168.1.1.
            dhcp_from (str): The first address the router gives out. Example: 192.168.1.100.
            dhcp_to (str): The last address the router gives out. Example: 192.168.1.200.
            is_default (bool): True while you have saved no template for the model, so ours applies.
            routers_changed (int): How many of your managed routers the change reaches. Example: 12.
     """

    model: ManagedRouterModel
    wifi_securities_offered: list[RouterTemplateWifiSecuritiesOfferedItem]
    wifi_name_prefix: str
    wifi_security: RouterTemplateWifiSecurity
    lan_address: str
    dhcp_from: str
    dhcp_to: str
    is_default: bool
    routers_changed: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.managed_router_model import ManagedRouterModel # noqa: PLC0415
        model = self.model.to_dict()

        wifi_securities_offered = []
        for wifi_securities_offered_item_data in self.wifi_securities_offered:
            wifi_securities_offered_item: str = wifi_securities_offered_item_data
            wifi_securities_offered.append(wifi_securities_offered_item)



        wifi_name_prefix = self.wifi_name_prefix

        wifi_security: str = self.wifi_security

        lan_address = self.lan_address

        dhcp_from = self.dhcp_from

        dhcp_to = self.dhcp_to

        is_default = self.is_default

        routers_changed = self.routers_changed


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "model": model,
            "wifiSecuritiesOffered": wifi_securities_offered,
            "wifiNamePrefix": wifi_name_prefix,
            "wifiSecurity": wifi_security,
            "lanAddress": lan_address,
            "dhcpFrom": dhcp_from,
            "dhcpTo": dhcp_to,
            "isDefault": is_default,
            "routersChanged": routers_changed,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.managed_router_model import ManagedRouterModel # noqa: PLC0415
        d = dict(src_dict)
        model = ManagedRouterModel.from_dict(d.pop("model"))




        wifi_securities_offered = []
        _wifi_securities_offered = d.pop("wifiSecuritiesOffered")
        for wifi_securities_offered_item_data in (_wifi_securities_offered):
            wifi_securities_offered_item = check_router_template_wifi_securities_offered_item(wifi_securities_offered_item_data)



            wifi_securities_offered.append(wifi_securities_offered_item)


        wifi_name_prefix = d.pop("wifiNamePrefix")

        wifi_security = check_router_template_wifi_security(d.pop("wifiSecurity"))




        lan_address = d.pop("lanAddress")

        dhcp_from = d.pop("dhcpFrom")

        dhcp_to = d.pop("dhcpTo")

        is_default = d.pop("isDefault")

        routers_changed = d.pop("routersChanged")

        put_data_router_template_response_200_result = cls(
            model=model,
            wifi_securities_offered=wifi_securities_offered,
            wifi_name_prefix=wifi_name_prefix,
            wifi_security=wifi_security,
            lan_address=lan_address,
            dhcp_from=dhcp_from,
            dhcp_to=dhcp_to,
            is_default=is_default,
            routers_changed=routers_changed,
        )


        put_data_router_template_response_200_result.additional_properties = d
        return put_data_router_template_response_200_result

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
