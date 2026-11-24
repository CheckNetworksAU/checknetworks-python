from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.order_state_event_notification_type import check_order_state_event_notification_type
from ..models.order_state_event_notification_type import OrderStateEventNotificationType
from ..models.order_state_event_state import check_order_state_event_state
from ..models.order_state_event_state import OrderStateEventState
from ..models.order_state_event_sub_state import check_order_state_event_sub_state
from ..models.order_state_event_sub_state import OrderStateEventSubState
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="OrderStateEvent")



@_attrs_define
class OrderStateEvent:
    """ 
        Attributes:
            id (str | Unset): Unique NBN identifier for the Product Order
            href (str | Unset): Hyperlink to access the order
            notification_type (OrderStateEventNotificationType | Unset): Type of notification for the event Example:
                OrderAcknowledged.
            object_type (str | Unset): Unique identifier specific to a reason
            external_id (str | Unset): RSP Reference ID
            state (OrderStateEventState | Unset): State of the Event Example: Acknowledged.
            sub_state (OrderStateEventSubState | Unset): Tracks the lifecycle sub status of the product order Example: Held.
     """

    id: str | Unset = UNSET
    href: str | Unset = UNSET
    notification_type: OrderStateEventNotificationType | Unset = UNSET
    object_type: str | Unset = UNSET
    external_id: str | Unset = UNSET
    state: OrderStateEventState | Unset = UNSET
    sub_state: OrderStateEventSubState | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        href = self.href

        notification_type: str | Unset = UNSET
        if not isinstance(self.notification_type, Unset):
            notification_type = self.notification_type


        object_type = self.object_type

        external_id = self.external_id

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state


        sub_state: str | Unset = UNSET
        if not isinstance(self.sub_state, Unset):
            sub_state = self.sub_state



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if href is not UNSET:
            field_dict["href"] = href
        if notification_type is not UNSET:
            field_dict["notificationType"] = notification_type
        if object_type is not UNSET:
            field_dict["objectType"] = object_type
        if external_id is not UNSET:
            field_dict["externalID"] = external_id
        if state is not UNSET:
            field_dict["state"] = state
        if sub_state is not UNSET:
            field_dict["subState"] = sub_state

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        href = d.pop("href", UNSET)

        _notification_type = d.pop("notificationType", UNSET)
        notification_type: OrderStateEventNotificationType | Unset
        if isinstance(_notification_type,  Unset):
            notification_type = UNSET
        else:
            notification_type = check_order_state_event_notification_type(_notification_type)




        object_type = d.pop("objectType", UNSET)

        external_id = d.pop("externalID", UNSET)

        _state = d.pop("state", UNSET)
        state: OrderStateEventState | Unset
        if isinstance(_state,  Unset):
            state = UNSET
        else:
            state = check_order_state_event_state(_state)




        _sub_state = d.pop("subState", UNSET)
        sub_state: OrderStateEventSubState | Unset
        if isinstance(_sub_state,  Unset):
            sub_state = UNSET
        else:
            sub_state = check_order_state_event_sub_state(_sub_state)




        order_state_event = cls(
            id=id,
            href=href,
            notification_type=notification_type,
            object_type=object_type,
            external_id=external_id,
            state=state,
            sub_state=sub_state,
        )


        order_state_event.additional_properties = d
        return order_state_event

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
