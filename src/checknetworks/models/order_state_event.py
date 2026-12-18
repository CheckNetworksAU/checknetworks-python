from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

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
            href (str | Unset): Hyperlink to the order on this API
            notification_type (str | Unset): What changed. nbn adds kinds over time, so read an unknown one as a
                progress update. Kinds seen include OrderAcknowledged, OrderAccepted,
                OrderScheduled, OrderRescheduled, OrderOnSchedule, SiteSurveyScheduled,
                SiteSurveyRescheduled, SiteSurveyComplete, AppointmentScheduled,
                AppointmentRescheduled, AppointmentCompleted, ConstructionStarted,
                ConstructionCompleted, RemediationCompleted, ServiceTestCompleted,
                KeepCustomerInformed, RSPActionRequired, InformationRequiredReminder,
                RSPActionCompleted, LocationChanged, OrderRejected, OrderCancelled and
                OrderCompleted. Example: OrderAcknowledged.
            object_type (str | Unset): The kind of record the event is about. Example: ProductOrder.
            state (OrderStateEventState | Unset): State of the order after the event Example: Acknowledged.
            sub_state (OrderStateEventSubState | Unset): Tracks the lifecycle sub status of the product order Example: Held.
     """

    id: str | Unset = UNSET
    href: str | Unset = UNSET
    notification_type: str | Unset = UNSET
    object_type: str | Unset = UNSET
    state: OrderStateEventState | Unset = UNSET
    sub_state: OrderStateEventSubState | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        href = self.href

        notification_type = self.notification_type

        object_type = self.object_type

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

        notification_type = d.pop("notificationType", UNSET)

        object_type = d.pop("objectType", UNSET)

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
