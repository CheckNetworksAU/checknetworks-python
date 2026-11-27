from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_usage_threshold_event_event_type import check_webhook_usage_threshold_event_event_type
from ..models.webhook_usage_threshold_event_event_type import WebhookUsageThresholdEventEventType
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.webhook_usage_threshold_event_data import WebhookUsageThresholdEventData





T = TypeVar("T", bound="WebhookUsageThresholdEvent")



@_attrs_define
class WebhookUsageThresholdEvent:
    """ The delivery envelope for `usage.thresholdReached`. One of your end users' data services has used 50, 85 or 100% of
    its monthly allowance. We send it once for each of those levels in a month, while usage notices are on for your
    account. We send it whether or not the end user could be told. An end user with no contact details still sends it.

        Attributes:
            event_id (UUID): Unique for each event we emit. One emit shares one id across all your endpoints. Use it to
                deduplicate.
            event_type (WebhookUsageThresholdEventEventType):
            occurred_at (datetime.datetime):
            sequence (int): A counter for the deliveries to this endpoint. Each delivery queued for it takes the next
                number. A redelivery or a replay is a new delivery, so it takes a new, higher number, and an old event sent
                again sorts after newer ones. Do not order events by it. Order them by `occurredAt`, which a redelivery keeps,
                and use `eventId` to drop repeats. Example: 1042.
            data (WebhookUsageThresholdEventData):
     """

    event_id: UUID
    event_type: WebhookUsageThresholdEventEventType
    occurred_at: datetime.datetime
    sequence: int
    data: WebhookUsageThresholdEventData
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.webhook_usage_threshold_event_data import WebhookUsageThresholdEventData # noqa: PLC0415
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
        from ..models.webhook_usage_threshold_event_data import WebhookUsageThresholdEventData # noqa: PLC0415
        d = dict(src_dict)
        event_id = UUID(d.pop("eventId"))




        event_type = check_webhook_usage_threshold_event_event_type(d.pop("eventType"))




        occurred_at = datetime.datetime.fromisoformat(d.pop("occurredAt"))




        sequence = d.pop("sequence")

        data = WebhookUsageThresholdEventData.from_dict(d.pop("data"))




        webhook_usage_threshold_event = cls(
            event_id=event_id,
            event_type=event_type,
            occurred_at=occurred_at,
            sequence=sequence,
            data=data,
        )


        webhook_usage_threshold_event.additional_properties = d
        return webhook_usage_threshold_event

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
