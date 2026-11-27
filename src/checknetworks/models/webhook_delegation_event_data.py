from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_delegation_event_data_action import check_webhook_delegation_event_data_action
from ..models.webhook_delegation_event_data_action import WebhookDelegationEventDataAction
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="WebhookDelegationEventData")



@_attrs_define
class WebhookDelegationEventData:
    """ 
        Attributes:
            delegation_id (UUID): The delegation's id, as the delegation calls give it.
            action (WebhookDelegationEventDataAction): The step that was done.
            port_reference (None | str): The port's reference, for `confirmPort` and `confirmAuthority`. Null otherwise.
                Example: LNP-7K2M9Q.
            order_id (None | str): The data order's id, for `pickAppointment`. Null otherwise. Example: ORD000000000123.
            used_at (datetime.datetime):
     """

    delegation_id: UUID
    action: WebhookDelegationEventDataAction
    port_reference: None | str
    order_id: None | str
    used_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        delegation_id = str(self.delegation_id)

        action: str = self.action

        port_reference: None | str
        port_reference = self.port_reference

        order_id: None | str
        order_id = self.order_id

        used_at = self.used_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "delegationId": delegation_id,
            "action": action,
            "portReference": port_reference,
            "orderId": order_id,
            "usedAt": used_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        delegation_id = UUID(d.pop("delegationId"))




        action = check_webhook_delegation_event_data_action(d.pop("action"))




        def _parse_port_reference(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        port_reference = _parse_port_reference(d.pop("portReference"))


        def _parse_order_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        order_id = _parse_order_id(d.pop("orderId"))


        used_at = datetime.datetime.fromisoformat(d.pop("usedAt"))




        webhook_delegation_event_data = cls(
            delegation_id=delegation_id,
            action=action,
            port_reference=port_reference,
            order_id=order_id,
            used_at=used_at,
        )


        webhook_delegation_event_data.additional_properties = d
        return webhook_delegation_event_data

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
