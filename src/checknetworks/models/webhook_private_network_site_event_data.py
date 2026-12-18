from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_private_network_site_event_data_change import check_webhook_private_network_site_event_data_change
from ..models.webhook_private_network_site_event_data_change import WebhookPrivateNetworkSiteEventDataChange
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.private_network_site import PrivateNetworkSite
  from ..models.webhook_private_network_site_event_data_network import WebhookPrivateNetworkSiteEventDataNetwork





T = TypeVar("T", bound="WebhookPrivateNetworkSiteEventData")



@_attrs_define
class WebhookPrivateNetworkSiteEventData:
    """ 
        Attributes:
            change (WebhookPrivateNetworkSiteEventDataChange): What changed: the site `added`, `cut`, `restored` or
                `removed`, or `path` when our network applied it, cut it, removed it or could not apply it (`site.pathState`).
            network (WebhookPrivateNetworkSiteEventDataNetwork):
            site (PrivateNetworkSite): One site of a private network: one of your data services delivered at layer 2, or a
                tag on one of your interconnects.
            at (datetime.datetime):
            end_user (None | str | Unset): The network's end user's number; null for your own.
     """

    change: WebhookPrivateNetworkSiteEventDataChange
    network: WebhookPrivateNetworkSiteEventDataNetwork
    site: PrivateNetworkSite
    at: datetime.datetime
    end_user: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.private_network_site import PrivateNetworkSite # noqa: PLC0415
        from ..models.webhook_private_network_site_event_data_network import WebhookPrivateNetworkSiteEventDataNetwork # noqa: PLC0415
        change: str = self.change

        network = self.network.to_dict()

        site = self.site.to_dict()

        at = self.at.isoformat()

        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "change": change,
            "network": network,
            "site": site,
            "at": at,
        })
        if end_user is not UNSET:
            field_dict["endUser"] = end_user

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.private_network_site import PrivateNetworkSite # noqa: PLC0415
        from ..models.webhook_private_network_site_event_data_network import WebhookPrivateNetworkSiteEventDataNetwork # noqa: PLC0415
        d = dict(src_dict)
        change = check_webhook_private_network_site_event_data_change(d.pop("change"))




        network = WebhookPrivateNetworkSiteEventDataNetwork.from_dict(d.pop("network"))




        site = PrivateNetworkSite.from_dict(d.pop("site"))




        at = datetime.datetime.fromisoformat(d.pop("at"))




        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


        webhook_private_network_site_event_data = cls(
            change=change,
            network=network,
            site=site,
            at=at,
            end_user=end_user,
        )


        webhook_private_network_site_event_data.additional_properties = d
        return webhook_private_network_site_event_data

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
