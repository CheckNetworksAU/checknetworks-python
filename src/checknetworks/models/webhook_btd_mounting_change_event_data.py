from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_btd_mounting_change_event_data_mounting import check_webhook_btd_mounting_change_event_data_mounting
from ..models.webhook_btd_mounting_change_event_data_mounting import WebhookBtdMountingChangeEventDataMounting
from ..models.webhook_btd_mounting_change_event_data_order_type import check_webhook_btd_mounting_change_event_data_order_type
from ..models.webhook_btd_mounting_change_event_data_order_type import WebhookBtdMountingChangeEventDataOrderType
from ..models.webhook_btd_mounting_change_event_data_status import check_webhook_btd_mounting_change_event_data_status
from ..models.webhook_btd_mounting_change_event_data_status import WebhookBtdMountingChangeEventDataStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="WebhookBtdMountingChangeEventData")



@_attrs_define
class WebhookBtdMountingChangeEventData:
    """ 
        Attributes:
            order_id (UUID): The Enterprise Ethernet order's id, as `id` on `GET /nbn/enterprise-ethernet/orders/{orderId}`.
            order_type (WebhookBtdMountingChangeEventDataOrderType): Always `enterpriseEthernet`.
            id (UUID): The change's id, as `id` in the order's `btdMountingChange`.
            mounting (WebhookBtdMountingChangeEventDataMounting): The mounting asked for.
            device_version (str): The BTD device version asked for. Example: BTD-2.1.
            status (WebhookBtdMountingChangeEventDataStatus): `Done` on `order.btdMountingChanged`, `Refused` on
                `order.btdMountingChangeRefused`.
            reason (str | Unset): Why the change was refused. On `order.btdMountingChangeRefused` only.
            order_reference (str | Unset): Your own reference for the order, when it has one.
            external_ref (str | Unset): Your externalRef on the order, or on its service once it has one. Absent when none
                is set.
            requested_at (datetime.datetime | Unset): When you asked for the change.
            decided_at (datetime.datetime | Unset): When our staff recorded the outcome.
     """

    order_id: UUID
    order_type: WebhookBtdMountingChangeEventDataOrderType
    id: UUID
    mounting: WebhookBtdMountingChangeEventDataMounting
    device_version: str
    status: WebhookBtdMountingChangeEventDataStatus
    reason: str | Unset = UNSET
    order_reference: str | Unset = UNSET
    external_ref: str | Unset = UNSET
    requested_at: datetime.datetime | Unset = UNSET
    decided_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        order_id = str(self.order_id)

        order_type: str = self.order_type

        id = str(self.id)

        mounting: str = self.mounting

        device_version = self.device_version

        status: str = self.status

        reason = self.reason

        order_reference = self.order_reference

        external_ref = self.external_ref

        requested_at: str | Unset = UNSET
        if not isinstance(self.requested_at, Unset):
            requested_at = self.requested_at.isoformat()

        decided_at: str | Unset = UNSET
        if not isinstance(self.decided_at, Unset):
            decided_at = self.decided_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "orderId": order_id,
            "orderType": order_type,
            "id": id,
            "mounting": mounting,
            "deviceVersion": device_version,
            "status": status,
        })
        if reason is not UNSET:
            field_dict["reason"] = reason
        if order_reference is not UNSET:
            field_dict["orderReference"] = order_reference
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if requested_at is not UNSET:
            field_dict["requestedAt"] = requested_at
        if decided_at is not UNSET:
            field_dict["decidedAt"] = decided_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        order_id = UUID(d.pop("orderId"))




        order_type = check_webhook_btd_mounting_change_event_data_order_type(d.pop("orderType"))




        id = UUID(d.pop("id"))




        mounting = check_webhook_btd_mounting_change_event_data_mounting(d.pop("mounting"))




        device_version = d.pop("deviceVersion")

        status = check_webhook_btd_mounting_change_event_data_status(d.pop("status"))




        reason = d.pop("reason", UNSET)

        order_reference = d.pop("orderReference", UNSET)

        external_ref = d.pop("externalRef", UNSET)

        _requested_at = d.pop("requestedAt", UNSET)
        requested_at: datetime.datetime | Unset
        if isinstance(_requested_at,  Unset):
            requested_at = UNSET
        else:
            requested_at = datetime.datetime.fromisoformat(_requested_at)




        _decided_at = d.pop("decidedAt", UNSET)
        decided_at: datetime.datetime | Unset
        if isinstance(_decided_at,  Unset):
            decided_at = UNSET
        else:
            decided_at = datetime.datetime.fromisoformat(_decided_at)




        webhook_btd_mounting_change_event_data = cls(
            order_id=order_id,
            order_type=order_type,
            id=id,
            mounting=mounting,
            device_version=device_version,
            status=status,
            reason=reason,
            order_reference=order_reference,
            external_ref=external_ref,
            requested_at=requested_at,
            decided_at=decided_at,
        )


        webhook_btd_mounting_change_event_data.additional_properties = d
        return webhook_btd_mounting_change_event_data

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
