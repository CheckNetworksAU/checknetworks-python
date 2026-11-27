from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.order_history_event_type import check_order_history_event_type
from ..models.order_history_event_type import OrderHistoryEventType
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.order_state_event import OrderStateEvent
  from ..models.reason_code import ReasonCode





T = TypeVar("T", bound="OrderHistory")



@_attrs_define
class OrderHistory:
    """ 
        Attributes:
            event_id (str | Unset): Unique ID identifying this event.
            event_time (str | Unset): Timestamp of the response
            event_type (OrderHistoryEventType | Unset): Type of event. Matches the callback Event Type. Example:
                OrderStateChangeNotification.
            event_note (ReasonCode | Unset):
            event (OrderStateEvent | Unset):
     """

    event_id: str | Unset = UNSET
    event_time: str | Unset = UNSET
    event_type: OrderHistoryEventType | Unset = UNSET
    event_note: ReasonCode | Unset = UNSET
    event: OrderStateEvent | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.order_state_event import OrderStateEvent # noqa: PLC0415
        from ..models.reason_code import ReasonCode # noqa: PLC0415
        event_id = self.event_id

        event_time = self.event_time

        event_type: str | Unset = UNSET
        if not isinstance(self.event_type, Unset):
            event_type = self.event_type


        event_note: dict[str, Any] | Unset = UNSET
        if not isinstance(self.event_note, Unset):
            event_note = self.event_note.to_dict()

        event: dict[str, Any] | Unset = UNSET
        if not isinstance(self.event, Unset):
            event = self.event.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if event_id is not UNSET:
            field_dict["eventId"] = event_id
        if event_time is not UNSET:
            field_dict["eventTime"] = event_time
        if event_type is not UNSET:
            field_dict["eventType"] = event_type
        if event_note is not UNSET:
            field_dict["eventNote"] = event_note
        if event is not UNSET:
            field_dict["event"] = event

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.order_state_event import OrderStateEvent # noqa: PLC0415
        from ..models.reason_code import ReasonCode # noqa: PLC0415
        d = dict(src_dict)
        event_id = d.pop("eventId", UNSET)

        event_time = d.pop("eventTime", UNSET)

        _event_type = d.pop("eventType", UNSET)
        event_type: OrderHistoryEventType | Unset
        if isinstance(_event_type,  Unset):
            event_type = UNSET
        else:
            event_type = check_order_history_event_type(_event_type)




        _event_note = d.pop("eventNote", UNSET)
        event_note: ReasonCode | Unset
        if isinstance(_event_note,  Unset):
            event_note = UNSET
        else:
            event_note = ReasonCode.from_dict(_event_note)




        _event = d.pop("event", UNSET)
        event: OrderStateEvent | Unset
        if isinstance(_event,  Unset):
            event = UNSET
        else:
            event = OrderStateEvent.from_dict(_event)




        order_history = cls(
            event_id=event_id,
            event_time=event_time,
            event_type=event_type,
            event_note=event_note,
            event=event,
        )


        order_history.additional_properties = d
        return order_history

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
