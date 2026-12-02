from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_order_delayed_event_data_delayed_by import check_webhook_order_delayed_event_data_delayed_by
from ..models.webhook_order_delayed_event_data_delayed_by import WebhookOrderDelayedEventDataDelayedBy
from ..models.webhook_order_delayed_event_data_network import check_webhook_order_delayed_event_data_network
from ..models.webhook_order_delayed_event_data_network import WebhookOrderDelayedEventDataNetwork
from ..models.webhook_order_delayed_event_data_order_type import check_webhook_order_delayed_event_data_order_type
from ..models.webhook_order_delayed_event_data_order_type import WebhookOrderDelayedEventDataOrderType
from ..models.webhook_order_delayed_event_data_type import check_webhook_order_delayed_event_data_type
from ..models.webhook_order_delayed_event_data_type import WebhookOrderDelayedEventDataType
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="WebhookOrderDelayedEventData")



@_attrs_define
class WebhookOrderDelayedEventData:
    """ 
        Attributes:
            delayed_by (WebhookOrderDelayedEventDataDelayedBy | Unset): Whose delay it is. `wholesaler` is an order held for
                a later submit time, by you or your API key. `carrier` is the carrier pushing back an order we sent.
            delayed_order_id (None | str | Unset): The held order's PND, as /data/orders/delayed and /nbn/orders/delayed
                name it. Null when `delayedBy` is `carrier`. Example: PND000000012345.
            order_id (None | str | Unset): The order's id on `/data/orders`, when `delayedBy` is `carrier`. Null for a held
                order, which the carrier does not have yet. Example: OPO000123456.
            order_type (WebhookOrderDelayedEventDataOrderType | Unset):
            type_ (WebhookOrderDelayedEventDataType | Unset): What the order is for, the same as `type` on `/data/orders`.
            network (WebhookOrderDelayedEventDataNetwork | Unset):
            order_reference (None | str | Unset): Your own reference, as supplied when the order was placed.
            external_ref (None | str | Unset): Your own reference for the service, as you gave it in `externalRef` when you
                placed the order, or as the service holds it now. Null when there is none. Example: CRM-SVC-1042.
            end_user (None | str | Unset): The end user's number, as `/data/orders` gives it. Null when the order has none.
                Example: 100042.
            submit_date_time (datetime.datetime | None | Unset): When a held order will be sent. Null while it is held for
                you, and when `delayedBy` is `carrier`.
            held_for_action (bool | Unset): True when the order was not sent at its time and needs you. Fix the cause and
                submit it now, give it a new time, or cancel it. Always false when `delayedBy` is `carrier`.
            held_reason (None | str | Unset): Why the order was not sent, while heldForAction is true.
            planned_completion_date (None | str | Unset): When `delayedBy` is `carrier`, the completion date the carrier now
                gives, as the carrier gave it: a date, or a date and time. The carrier order read shows the same date. Null for
                a held order, and when the carrier gave no date. Example: 2026-01-19.
     """

    delayed_by: WebhookOrderDelayedEventDataDelayedBy | Unset = UNSET
    delayed_order_id: None | str | Unset = UNSET
    order_id: None | str | Unset = UNSET
    order_type: WebhookOrderDelayedEventDataOrderType | Unset = UNSET
    type_: WebhookOrderDelayedEventDataType | Unset = UNSET
    network: WebhookOrderDelayedEventDataNetwork | Unset = UNSET
    order_reference: None | str | Unset = UNSET
    external_ref: None | str | Unset = UNSET
    end_user: None | str | Unset = UNSET
    submit_date_time: datetime.datetime | None | Unset = UNSET
    held_for_action: bool | Unset = UNSET
    held_reason: None | str | Unset = UNSET
    planned_completion_date: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        delayed_by: str | Unset = UNSET
        if not isinstance(self.delayed_by, Unset):
            delayed_by = self.delayed_by


        delayed_order_id: None | str | Unset
        if isinstance(self.delayed_order_id, Unset):
            delayed_order_id = UNSET
        else:
            delayed_order_id = self.delayed_order_id

        order_id: None | str | Unset
        if isinstance(self.order_id, Unset):
            order_id = UNSET
        else:
            order_id = self.order_id

        order_type: str | Unset = UNSET
        if not isinstance(self.order_type, Unset):
            order_type = self.order_type


        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        network: str | Unset = UNSET
        if not isinstance(self.network, Unset):
            network = self.network


        order_reference: None | str | Unset
        if isinstance(self.order_reference, Unset):
            order_reference = UNSET
        else:
            order_reference = self.order_reference

        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref

        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user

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

        planned_completion_date: None | str | Unset
        if isinstance(self.planned_completion_date, Unset):
            planned_completion_date = UNSET
        else:
            planned_completion_date = self.planned_completion_date


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if delayed_by is not UNSET:
            field_dict["delayedBy"] = delayed_by
        if delayed_order_id is not UNSET:
            field_dict["delayedOrderId"] = delayed_order_id
        if order_id is not UNSET:
            field_dict["orderId"] = order_id
        if order_type is not UNSET:
            field_dict["orderType"] = order_type
        if type_ is not UNSET:
            field_dict["type"] = type_
        if network is not UNSET:
            field_dict["network"] = network
        if order_reference is not UNSET:
            field_dict["orderReference"] = order_reference
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if submit_date_time is not UNSET:
            field_dict["submitDateTime"] = submit_date_time
        if held_for_action is not UNSET:
            field_dict["heldForAction"] = held_for_action
        if held_reason is not UNSET:
            field_dict["heldReason"] = held_reason
        if planned_completion_date is not UNSET:
            field_dict["plannedCompletionDate"] = planned_completion_date

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _delayed_by = d.pop("delayedBy", UNSET)
        delayed_by: WebhookOrderDelayedEventDataDelayedBy | Unset
        if isinstance(_delayed_by,  Unset):
            delayed_by = UNSET
        else:
            delayed_by = check_webhook_order_delayed_event_data_delayed_by(_delayed_by)




        def _parse_delayed_order_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        delayed_order_id = _parse_delayed_order_id(d.pop("delayedOrderId", UNSET))


        def _parse_order_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_id = _parse_order_id(d.pop("orderId", UNSET))


        _order_type = d.pop("orderType", UNSET)
        order_type: WebhookOrderDelayedEventDataOrderType | Unset
        if isinstance(_order_type,  Unset):
            order_type = UNSET
        else:
            order_type = check_webhook_order_delayed_event_data_order_type(_order_type)




        _type_ = d.pop("type", UNSET)
        type_: WebhookOrderDelayedEventDataType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_webhook_order_delayed_event_data_type(_type_)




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


        def _parse_external_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_ref = _parse_external_ref(d.pop("externalRef", UNSET))


        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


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


        def _parse_planned_completion_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        planned_completion_date = _parse_planned_completion_date(d.pop("plannedCompletionDate", UNSET))


        webhook_order_delayed_event_data = cls(
            delayed_by=delayed_by,
            delayed_order_id=delayed_order_id,
            order_id=order_id,
            order_type=order_type,
            type_=type_,
            network=network,
            order_reference=order_reference,
            external_ref=external_ref,
            end_user=end_user,
            submit_date_time=submit_date_time,
            held_for_action=held_for_action,
            held_reason=held_reason,
            planned_completion_date=planned_completion_date,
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
