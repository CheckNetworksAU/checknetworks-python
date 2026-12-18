from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_order_awaiting_event_data_network import check_webhook_order_awaiting_event_data_network
from ..models.webhook_order_awaiting_event_data_network import WebhookOrderAwaitingEventDataNetwork
from ..models.webhook_order_awaiting_event_data_order_type import check_webhook_order_awaiting_event_data_order_type
from ..models.webhook_order_awaiting_event_data_order_type import WebhookOrderAwaitingEventDataOrderType
from ..models.webhook_order_awaiting_event_data_type import check_webhook_order_awaiting_event_data_type
from ..models.webhook_order_awaiting_event_data_type import WebhookOrderAwaitingEventDataType
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="WebhookOrderAwaitingEventData")



@_attrs_define
class WebhookOrderAwaitingEventData:
    """ 
        Attributes:
            order_id (str | Unset): The order's id until the carrier has it. It is our PND. It keeps finding the order on
                /data/orders/{orderId} afterwards. Example: PND000000012345.
            order_type (WebhookOrderAwaitingEventDataOrderType | Unset):
            type_ (WebhookOrderAwaitingEventDataType | Unset): What the order is for, the same as `type` on `/data/orders`.
            network (WebhookOrderAwaitingEventDataNetwork | Unset):
            location_id (str | Unset): The premises the order is for (LOC # or OPC #). Example: LOC000079427928.
            order_reference (None | str | Unset): Your own reference, as supplied when the order was placed.
            external_ref (None | str | Unset): Your own reference for the service, as you gave it in `externalRef` when you
                placed the order. Null when you gave none. Example: CRM-SVC-1042.
            end_user (None | str | Unset): The end user's number, as `/data/orders` gives it. Null when the order has none.
                Example: 100042.
            status_reason (str | Unset): What the order needs from you.
            demand_type (None | str | Unset): The appointment type a technician visit for this order needs, as the order's
                timeslots read uses it. Null on `order.provisioningRequired`. Example: Standard Install.
            expires_at (datetime.datetime | Unset): When the order is cancelled if it is still waiting.
     """

    order_id: str | Unset = UNSET
    order_type: WebhookOrderAwaitingEventDataOrderType | Unset = UNSET
    type_: WebhookOrderAwaitingEventDataType | Unset = UNSET
    network: WebhookOrderAwaitingEventDataNetwork | Unset = UNSET
    location_id: str | Unset = UNSET
    order_reference: None | str | Unset = UNSET
    external_ref: None | str | Unset = UNSET
    end_user: None | str | Unset = UNSET
    status_reason: str | Unset = UNSET
    demand_type: None | str | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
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


        location_id = self.location_id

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

        status_reason = self.status_reason

        demand_type: None | str | Unset
        if isinstance(self.demand_type, Unset):
            demand_type = UNSET
        else:
            demand_type = self.demand_type

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if order_id is not UNSET:
            field_dict["orderId"] = order_id
        if order_type is not UNSET:
            field_dict["orderType"] = order_type
        if type_ is not UNSET:
            field_dict["type"] = type_
        if network is not UNSET:
            field_dict["network"] = network
        if location_id is not UNSET:
            field_dict["locationId"] = location_id
        if order_reference is not UNSET:
            field_dict["orderReference"] = order_reference
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if status_reason is not UNSET:
            field_dict["statusReason"] = status_reason
        if demand_type is not UNSET:
            field_dict["demandType"] = demand_type
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        order_id = d.pop("orderId", UNSET)

        _order_type = d.pop("orderType", UNSET)
        order_type: WebhookOrderAwaitingEventDataOrderType | Unset
        if isinstance(_order_type,  Unset):
            order_type = UNSET
        else:
            order_type = check_webhook_order_awaiting_event_data_order_type(_order_type)




        _type_ = d.pop("type", UNSET)
        type_: WebhookOrderAwaitingEventDataType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_webhook_order_awaiting_event_data_type(_type_)




        _network = d.pop("network", UNSET)
        network: WebhookOrderAwaitingEventDataNetwork | Unset
        if isinstance(_network,  Unset):
            network = UNSET
        else:
            network = check_webhook_order_awaiting_event_data_network(_network)




        location_id = d.pop("locationId", UNSET)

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


        status_reason = d.pop("statusReason", UNSET)

        def _parse_demand_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        demand_type = _parse_demand_type(d.pop("demandType", UNSET))


        _expires_at = d.pop("expiresAt", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at,  Unset):
            expires_at = UNSET
        else:
            expires_at = datetime.datetime.fromisoformat(_expires_at)




        webhook_order_awaiting_event_data = cls(
            order_id=order_id,
            order_type=order_type,
            type_=type_,
            network=network,
            location_id=location_id,
            order_reference=order_reference,
            external_ref=external_ref,
            end_user=end_user,
            status_reason=status_reason,
            demand_type=demand_type,
            expires_at=expires_at,
        )


        webhook_order_awaiting_event_data.additional_properties = d
        return webhook_order_awaiting_event_data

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
