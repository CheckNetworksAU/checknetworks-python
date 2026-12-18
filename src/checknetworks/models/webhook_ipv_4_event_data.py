from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_ipv_4_event_data_action import check_webhook_ipv_4_event_data_action
from ..models.webhook_ipv_4_event_data_action import WebhookIpv4EventDataAction
from ..models.webhook_ipv_4_event_data_status import check_webhook_ipv_4_event_data_status
from ..models.webhook_ipv_4_event_data_status import WebhookIpv4EventDataStatus
from ..models.webhook_ipv_4_event_data_type import check_webhook_ipv_4_event_data_type
from ..models.webhook_ipv_4_event_data_type import WebhookIpv4EventDataType
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="WebhookIpv4EventData")



@_attrs_define
class WebhookIpv4EventData:
    """ 
        Attributes:
            service_id (str | Unset): The service's product reference, as `id` on `GET /data/services`. Example:
                PRI000123456789.
            type_ (WebhookIpv4EventDataType | Unset): The type asked for: `dynamic` for a dynamic public address, `static`
                for a static address where the network gives the address.
            action (WebhookIpv4EventDataAction | Unset): On a `static` request only: whether it added the address or removed
                it.
            status (WebhookIpv4EventDataStatus | Unset):
            reason (str | Unset): Why the ask was declined. On `data.ipv4.declined` only.
            ip_address (str | Unset): The service's new dynamic public address, or the static address added. On
                `data.ipv4.approved` only, and absent when the service has no address yet (it takes one when it is first
                connected) or a static address was removed. Example: 203.0.113.25.
            decided_at (datetime.datetime | Unset):
     """

    service_id: str | Unset = UNSET
    type_: WebhookIpv4EventDataType | Unset = UNSET
    action: WebhookIpv4EventDataAction | Unset = UNSET
    status: WebhookIpv4EventDataStatus | Unset = UNSET
    reason: str | Unset = UNSET
    ip_address: str | Unset = UNSET
    decided_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        service_id = self.service_id

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        action: str | Unset = UNSET
        if not isinstance(self.action, Unset):
            action = self.action


        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        reason = self.reason

        ip_address = self.ip_address

        decided_at: str | Unset = UNSET
        if not isinstance(self.decided_at, Unset):
            decided_at = self.decided_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if service_id is not UNSET:
            field_dict["serviceId"] = service_id
        if type_ is not UNSET:
            field_dict["type"] = type_
        if action is not UNSET:
            field_dict["action"] = action
        if status is not UNSET:
            field_dict["status"] = status
        if reason is not UNSET:
            field_dict["reason"] = reason
        if ip_address is not UNSET:
            field_dict["ipAddress"] = ip_address
        if decided_at is not UNSET:
            field_dict["decidedAt"] = decided_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        service_id = d.pop("serviceId", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: WebhookIpv4EventDataType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_webhook_ipv_4_event_data_type(_type_)




        _action = d.pop("action", UNSET)
        action: WebhookIpv4EventDataAction | Unset
        if isinstance(_action,  Unset):
            action = UNSET
        else:
            action = check_webhook_ipv_4_event_data_action(_action)




        _status = d.pop("status", UNSET)
        status: WebhookIpv4EventDataStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_webhook_ipv_4_event_data_status(_status)




        reason = d.pop("reason", UNSET)

        ip_address = d.pop("ipAddress", UNSET)

        _decided_at = d.pop("decidedAt", UNSET)
        decided_at: datetime.datetime | Unset
        if isinstance(_decided_at,  Unset):
            decided_at = UNSET
        else:
            decided_at = datetime.datetime.fromisoformat(_decided_at)




        webhook_ipv_4_event_data = cls(
            service_id=service_id,
            type_=type_,
            action=action,
            status=status,
            reason=reason,
            ip_address=ip_address,
            decided_at=decided_at,
        )


        webhook_ipv_4_event_data.additional_properties = d
        return webhook_ipv_4_event_data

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
