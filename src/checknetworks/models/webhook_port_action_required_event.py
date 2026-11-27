from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_port_action_required_event_event_type import check_webhook_port_action_required_event_event_type
from ..models.webhook_port_action_required_event_event_type import WebhookPortActionRequiredEventEventType
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.webhook_port_action_required_event_data import WebhookPortActionRequiredEventData





T = TypeVar("T", bound="WebhookPortActionRequiredEvent")



@_attrs_define
class WebhookPortActionRequiredEvent:
    """ The delivery envelope for `port.actionRequired`. A number port has arrived at a step only you can move. Today that
    is a mobile port-in waiting for the verification code its number's holder was sent. The same step also arrives as
    `order.statusChanged`.

        Attributes:
            event_id (UUID): Unique for each event we emit. One emit shares one id across all your endpoints. Use it to
                deduplicate.
            event_type (WebhookPortActionRequiredEventEventType):
            occurred_at (datetime.datetime):
            sequence (int): A counter for the deliveries to this endpoint. Each delivery queued for it takes the next
                number. A redelivery or a replay is a new delivery, so it takes a new, higher number, and an old event sent
                again sorts after newer ones. Do not order events by it. Order them by `occurredAt`, which a redelivery keeps,
                and use `eventId` to drop repeats. Example: 1042.
            data (WebhookPortActionRequiredEventData):
     """

    event_id: UUID
    event_type: WebhookPortActionRequiredEventEventType
    occurred_at: datetime.datetime
    sequence: int
    data: WebhookPortActionRequiredEventData
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.webhook_port_action_required_event_data import WebhookPortActionRequiredEventData # noqa: PLC0415
        event_id = str(self.event_id)

        event_type: str = self.event_type

        occurred_at = self.occurred_at.isoformat()

        sequence = self.sequence

        data = self.data.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "eventId": event_id,
            "eventType": event_type,
            "occurredAt": occurred_at,
            "sequence": sequence,
            "data": data,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_port_action_required_event_data import WebhookPortActionRequiredEventData # noqa: PLC0415
        d = dict(src_dict)
        event_id = UUID(d.pop("eventId"))




        event_type = check_webhook_port_action_required_event_event_type(d.pop("eventType"))




        occurred_at = datetime.datetime.fromisoformat(d.pop("occurredAt"))




        sequence = d.pop("sequence")

        data = WebhookPortActionRequiredEventData.from_dict(d.pop("data"))




        webhook_port_action_required_event = cls(
            event_id=event_id,
            event_type=event_type,
            occurred_at=occurred_at,
            sequence=sequence,
            data=data,
        )


        webhook_port_action_required_event.additional_properties = d
        return webhook_port_action_required_event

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
