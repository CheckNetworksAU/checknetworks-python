from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_charge_event_event_type import check_webhook_charge_event_event_type
from ..models.webhook_charge_event_event_type import WebhookChargeEventEventType
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.one_off_charge import OneOffCharge





T = TypeVar("T", bound="WebhookChargeEvent")



@_attrs_define
class WebhookChargeEvent:
    """ The delivery envelope for `charge.raised`. It covers a one-off charge raised on your account, as it is raised and
    before any invoice carries it. `data` is the charge as `GET /account/charges/{chargeId}` reads it. An endpoint
    filtered to services or an end user gets it when the charge's service or end user matches.

        Attributes:
            event_id (UUID): Unique for each event we emit. One emit shares one id across all your endpoints. Use it to
                deduplicate.
            event_type (WebhookChargeEventEventType):
            occurred_at (datetime.datetime):
            sequence (int): A counter for the deliveries to this endpoint. Each delivery queued for it takes the next
                number. A redelivery or a replay is a new delivery, so it takes a new, higher number, and an old event sent
                again sorts after newer ones. Do not order events by it. Order them by `occurredAt`, which a redelivery keeps,
                and use `eventId` to drop repeats. Example: 1042.
            data (OneOffCharge): A one-off charge on your account, from the moment it is raised: a setup fee, an early
                termination, a port fee, a charge on a ticket and so on. It waits for your next invoice. Once an issued invoice
                carries it, `status` is `invoiced` and the invoice fields are set. The invoice line has the same `chargeId`, so
                you can match the two.
     """

    event_id: UUID
    event_type: WebhookChargeEventEventType
    occurred_at: datetime.datetime
    sequence: int
    data: OneOffCharge
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.one_off_charge import OneOffCharge # noqa: PLC0415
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
        from ..models.one_off_charge import OneOffCharge # noqa: PLC0415
        d = dict(src_dict)
        event_id = UUID(d.pop("eventId"))




        event_type = check_webhook_charge_event_event_type(d.pop("eventType"))




        occurred_at = datetime.datetime.fromisoformat(d.pop("occurredAt"))




        sequence = d.pop("sequence")

        data = OneOffCharge.from_dict(d.pop("data"))




        webhook_charge_event = cls(
            event_id=event_id,
            event_type=event_type,
            occurred_at=occurred_at,
            sequence=sequence,
            data=data,
        )


        webhook_charge_event.additional_properties = d
        return webhook_charge_event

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
