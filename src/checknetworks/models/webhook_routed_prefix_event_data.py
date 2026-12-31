from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_routed_prefix_event_data_prefix_length import check_webhook_routed_prefix_event_data_prefix_length
from ..models.webhook_routed_prefix_event_data_prefix_length import WebhookRoutedPrefixEventDataPrefixLength
from ..models.webhook_routed_prefix_event_data_status import check_webhook_routed_prefix_event_data_status
from ..models.webhook_routed_prefix_event_data_status import WebhookRoutedPrefixEventDataStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="WebhookRoutedPrefixEventData")



@_attrs_define
class WebhookRoutedPrefixEventData:
    """ 
        Attributes:
            service_id (str | Unset): The service's product reference, as `id` on `GET /data/services`. Example:
                PRI000123456789.
            id (UUID | Unset): The block's id, as `id` in the service's `routedPrefixes`.
            prefix_length (WebhookRoutedPrefixEventDataPrefixLength | Unset): The size asked for, as a prefix length.
            addresses (int | Unset): Every address in the block, as counted towards the 64 a service may hold. Example: 16.
            status (WebhookRoutedPrefixEventDataStatus | Unset):
            prefix (str | Unset): The block routed to the service. On `data.routedPrefix.approved` only. Example:
                203.0.113.32/28.
            reason (str | Unset): Why the request was declined. On `data.routedPrefix.declined` only.
            decided_at (datetime.datetime | Unset):
     """

    service_id: str | Unset = UNSET
    id: UUID | Unset = UNSET
    prefix_length: WebhookRoutedPrefixEventDataPrefixLength | Unset = UNSET
    addresses: int | Unset = UNSET
    status: WebhookRoutedPrefixEventDataStatus | Unset = UNSET
    prefix: str | Unset = UNSET
    reason: str | Unset = UNSET
    decided_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        service_id = self.service_id

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        prefix_length: int | Unset = UNSET
        if not isinstance(self.prefix_length, Unset):
            prefix_length = self.prefix_length


        addresses = self.addresses

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        prefix = self.prefix

        reason = self.reason

        decided_at: str | Unset = UNSET
        if not isinstance(self.decided_at, Unset):
            decided_at = self.decided_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if service_id is not UNSET:
            field_dict["serviceId"] = service_id
        if id is not UNSET:
            field_dict["id"] = id
        if prefix_length is not UNSET:
            field_dict["prefixLength"] = prefix_length
        if addresses is not UNSET:
            field_dict["addresses"] = addresses
        if status is not UNSET:
            field_dict["status"] = status
        if prefix is not UNSET:
            field_dict["prefix"] = prefix
        if reason is not UNSET:
            field_dict["reason"] = reason
        if decided_at is not UNSET:
            field_dict["decidedAt"] = decided_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        service_id = d.pop("serviceId", UNSET)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        _prefix_length = d.pop("prefixLength", UNSET)
        prefix_length: WebhookRoutedPrefixEventDataPrefixLength | Unset
        if isinstance(_prefix_length,  Unset):
            prefix_length = UNSET
        else:
            prefix_length = check_webhook_routed_prefix_event_data_prefix_length(_prefix_length)




        addresses = d.pop("addresses", UNSET)

        _status = d.pop("status", UNSET)
        status: WebhookRoutedPrefixEventDataStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_webhook_routed_prefix_event_data_status(_status)




        prefix = d.pop("prefix", UNSET)

        reason = d.pop("reason", UNSET)

        _decided_at = d.pop("decidedAt", UNSET)
        decided_at: datetime.datetime | Unset
        if isinstance(_decided_at,  Unset):
            decided_at = UNSET
        else:
            decided_at = datetime.datetime.fromisoformat(_decided_at)




        webhook_routed_prefix_event_data = cls(
            service_id=service_id,
            id=id,
            prefix_length=prefix_length,
            addresses=addresses,
            status=status,
            prefix=prefix,
            reason=reason,
            decided_at=decided_at,
        )


        webhook_routed_prefix_event_data.additional_properties = d
        return webhook_routed_prefix_event_data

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
