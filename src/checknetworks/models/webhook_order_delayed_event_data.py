from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_order_delayed_event_data_network import check_webhook_order_delayed_event_data_network
from ..models.webhook_order_delayed_event_data_network import WebhookOrderDelayedEventDataNetwork
from ..models.webhook_order_delayed_event_data_order_type import check_webhook_order_delayed_event_data_order_type
from ..models.webhook_order_delayed_event_data_order_type import WebhookOrderDelayedEventDataOrderType
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="WebhookOrderDelayedEventData")



@_attrs_define
class WebhookOrderDelayedEventData:
    """ 
        Attributes:
            delayed_order_id (str | Unset): The held order's PND, as /data/orders/delayed and /nbn/orders/delayed name it.
                Example: PND000000012345.
            order_type (WebhookOrderDelayedEventDataOrderType | Unset):
            network (WebhookOrderDelayedEventDataNetwork | Unset):
            order_reference (None | str | Unset): Your own reference, as supplied when the order was placed.
            submit_date_time (datetime.datetime | None | Unset): When the order will be sent. Null while it is held for you.
            held_for_action (bool | Unset): True when the order was not sent at its time and needs you. Fix the cause and
                submit it now, give it a new time, or cancel it.
            held_reason (None | str | Unset): Why the order was not sent, while heldForAction is true.
     """

    delayed_order_id: str | Unset = UNSET
    order_type: WebhookOrderDelayedEventDataOrderType | Unset = UNSET
    network: WebhookOrderDelayedEventDataNetwork | Unset = UNSET
    order_reference: None | str | Unset = UNSET
    submit_date_time: datetime.datetime | None | Unset = UNSET
    held_for_action: bool | Unset = UNSET
    held_reason: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        delayed_order_id = self.delayed_order_id

        order_type: str | Unset = UNSET
        if not isinstance(self.order_type, Unset):
            order_type = self.order_type


        network: str | Unset = UNSET
        if not isinstance(self.network, Unset):
            network = self.network


        order_reference: None | str | Unset
        if isinstance(self.order_reference, Unset):
            order_reference = UNSET
        else:
            order_reference = self.order_reference

        submit_date_time: None | str | Unset
        if isinstance(self.submit_date_time, Unset):
            submit_date_time = UNSET
        elif isinstance(self.submit_date_time, datetime.datetime):
            submit_date_time = self.submit_date_time.isoformat()
        else:
            submit_date_time = self.submit_date_time

        held_for_action = self.held_for_action

        held_reason: None | str | Unset
        if isinstance(self.held_reason, Unset):
            held_reason = UNSET
        else:
            held_reason = self.held_reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if delayed_order_id is not UNSET:
            field_dict["delayedOrderId"] = delayed_order_id
        if order_type is not UNSET:
            field_dict["orderType"] = order_type
        if network is not UNSET:
            field_dict["network"] = network
        if order_reference is not UNSET:
            field_dict["orderReference"] = order_reference
        if submit_date_time is not UNSET:
            field_dict["submitDateTime"] = submit_date_time
        if held_for_action is not UNSET:
            field_dict["heldForAction"] = held_for_action
        if held_reason is not UNSET:
            field_dict["heldReason"] = held_reason

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        delayed_order_id = d.pop("delayedOrderId", UNSET)

        _order_type = d.pop("orderType", UNSET)
        order_type: WebhookOrderDelayedEventDataOrderType | Unset
        if isinstance(_order_type,  Unset):
            order_type = UNSET
        else:
            order_type = check_webhook_order_delayed_event_data_order_type(_order_type)




        _network = d.pop("network", UNSET)
        network: WebhookOrderDelayedEventDataNetwork | Unset
        if isinstance(_network,  Unset):
            network = UNSET
        else:
            network = check_webhook_order_delayed_event_data_network(_network)




        def _parse_order_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_reference = _parse_order_reference(d.pop("orderReference", UNSET))


        def _parse_submit_date_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                submit_date_time_type_0 = datetime.datetime.fromisoformat(data)



                return submit_date_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        submit_date_time = _parse_submit_date_time(d.pop("submitDateTime", UNSET))


        held_for_action = d.pop("heldForAction", UNSET)

        def _parse_held_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        held_reason = _parse_held_reason(d.pop("heldReason", UNSET))


        webhook_order_delayed_event_data = cls(
            delayed_order_id=delayed_order_id,
            order_type=order_type,
            network=network,
            order_reference=order_reference,
            submit_date_time=submit_date_time,
            held_for_action=held_for_action,
            held_reason=held_reason,
        )


        webhook_order_delayed_event_data.additional_properties = d
        return webhook_order_delayed_event_data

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
