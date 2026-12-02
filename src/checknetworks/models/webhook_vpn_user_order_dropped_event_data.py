from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_vpn_user_order_dropped_event_data_reason import check_webhook_vpn_user_order_dropped_event_data_reason
from ..models.webhook_vpn_user_order_dropped_event_data_reason import WebhookVpnUserOrderDroppedEventDataReason
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.webhook_vpn_user_order_dropped_event_data_group import WebhookVpnUserOrderDroppedEventDataGroup
  from ..models.webhook_vpn_user_order_dropped_event_data_users_item import WebhookVpnUserOrderDroppedEventDataUsersItem





T = TypeVar("T", bound="WebhookVpnUserOrderDroppedEventData")



@_attrs_define
class WebhookVpnUserOrderDroppedEventData:
    """ 
        Attributes:
            users (list[WebhookVpnUserOrderDroppedEventDataUsersItem]): The users the order would have made. Each `id` reads
                `404` and always will. Their charges never start.
            group (WebhookVpnUserOrderDroppedEventDataGroup): The group the users were ordered in.
            end_user (None | str): The number of the end user the users were for. Null when none. Example: 100042.
            reason (WebhookVpnUserOrderDroppedEventDataReason): Why the order was dropped. `accountSuspended`: our staff
                suspended your account. `endUserSuspended`: our staff suspended the end user the users were for.
                `externalRefTaken`: another VPN user on your account took the user's `externalRef` while the order waited; only
                those users are named, and the rest of the order is made.
            message (str): The reason in words, as the order's own `409` would say it. Example: Check Networks has suspended
                this end user. Contact support to have it lifted..
            at (datetime.datetime): When the order was dropped.
     """

    users: list[WebhookVpnUserOrderDroppedEventDataUsersItem]
    group: WebhookVpnUserOrderDroppedEventDataGroup
    end_user: None | str
    reason: WebhookVpnUserOrderDroppedEventDataReason
    message: str
    at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.webhook_vpn_user_order_dropped_event_data_group import WebhookVpnUserOrderDroppedEventDataGroup # noqa: PLC0415
        from ..models.webhook_vpn_user_order_dropped_event_data_users_item import WebhookVpnUserOrderDroppedEventDataUsersItem # noqa: PLC0415
        users = []
        for users_item_data in self.users:
            users_item = users_item_data.to_dict()
            users.append(users_item)



        group = self.group.to_dict()

        end_user: None | str
        end_user = self.end_user

        reason: str = self.reason

        message = self.message

        at = self.at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "users": users,
            "group": group,
            "endUser": end_user,
            "reason": reason,
            "message": message,
            "at": at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_vpn_user_order_dropped_event_data_group import WebhookVpnUserOrderDroppedEventDataGroup # noqa: PLC0415
        from ..models.webhook_vpn_user_order_dropped_event_data_users_item import WebhookVpnUserOrderDroppedEventDataUsersItem # noqa: PLC0415
        d = dict(src_dict)
        users = []
        _users = d.pop("users")
        for users_item_data in (_users):
            users_item = WebhookVpnUserOrderDroppedEventDataUsersItem.from_dict(users_item_data)



            users.append(users_item)


        group = WebhookVpnUserOrderDroppedEventDataGroup.from_dict(d.pop("group"))




        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        reason = check_webhook_vpn_user_order_dropped_event_data_reason(d.pop("reason"))




        message = d.pop("message")

        at = datetime.datetime.fromisoformat(d.pop("at"))




        webhook_vpn_user_order_dropped_event_data = cls(
            users=users,
            group=group,
            end_user=end_user,
            reason=reason,
            message=message,
            at=at,
        )


        webhook_vpn_user_order_dropped_event_data.additional_properties = d
        return webhook_vpn_user_order_dropped_event_data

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
