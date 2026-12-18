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
import datetime

if TYPE_CHECKING:
  from ..models.order_state_event import OrderStateEvent
  from ..models.reason_code import ReasonCode





T = TypeVar("T", bound="OrderHistory")



@_attrs_define
class OrderHistory:
    """ 
        Attributes:
            event_time (datetime.datetime): When nbn announced the change. Example: 2026-07-09T06:44:50Z.
            event_type (OrderHistoryEventType): Type of event. Matches the callback Event Type. Example:
                OrderStateChangeNotification.
            event (OrderStateEvent):
            event_id (str | Unset): Unique ID identifying this event, where nbn gave one.
            event_note (ReasonCode | Unset):
     """

    event_time: datetime.datetime
    event_type: OrderHistoryEventType
    event: OrderStateEvent
    event_id: str | Unset = UNSET
    event_note: ReasonCode | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.order_state_event import OrderStateEvent # noqa: PLC0415
        from ..models.reason_code import ReasonCode # noqa: PLC0415
        event_time = self.event_time.isoformat()

        event_type: str = self.event_type

        event = self.event.to_dict()

        event_id = self.event_id

        event_note: dict[str, Any] | Unset = UNSET
        if not isinstance(self.event_note, Unset):
            event_note = self.event_note.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "eventTime": event_time,
            "eventType": event_type,
            "event": event,
        })
        if event_id is not UNSET:
            field_dict["eventId"] = event_id
        if event_note is not UNSET:
            field_dict["eventNote"] = event_note

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.order_state_event import OrderStateEvent # noqa: PLC0415
        from ..models.reason_code import ReasonCode # noqa: PLC0415
        d = dict(src_dict)
        event_time = datetime.datetime.fromisoformat(d.pop("eventTime"))




        event_type = check_order_history_event_type(d.pop("eventType"))




        event = OrderStateEvent.from_dict(d.pop("event"))




        event_id = d.pop("eventId", UNSET)

        _event_note = d.pop("eventNote", UNSET)
        event_note: ReasonCode | Unset
        if isinstance(_event_note,  Unset):
            event_note = UNSET
        else:
            event_note = ReasonCode.from_dict(_event_note)




        order_history = cls(
            event_time=event_time,
            event_type=event_type,
            event=event,
            event_id=event_id,
            event_note=event_note,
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
