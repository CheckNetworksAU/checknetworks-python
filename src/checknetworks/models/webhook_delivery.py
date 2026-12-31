from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_delivery_status import check_webhook_delivery_status
from ..models.webhook_delivery_status import WebhookDeliveryStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="WebhookDelivery")



@_attrs_define
class WebhookDelivery:
    """ One attempted delivery of one event to one endpoint. We record each delivery
    before we attempt it, and we never remove it. The history survives a failed
    endpoint, and it survives the endpoint being deleted.

        Attributes:
            id (UUID): The delivery id. Use it to redeliver. Opaque.
            event_id (UUID): The event's id, as sent in the `eventId` field of the delivered payload.
                A redelivery carries the SAME `eventId` as the attempt it replays, so
                handlers that de-duplicate on it treat the replay as the same event.
            event_type (str):  Example: ticket.replied.
            status (WebhookDeliveryStatus): `queued` is in flight, `delivered` was acknowledged with a 2xx, and
                `dead` exhausted its retries.
            attempts (int): Delivery attempts made so far for this record.
            created_at (datetime.datetime):
            webhook_id (UUID | Unset): The endpoint it went to, as `GET /webhooks` names it.
            test (bool | Unset): `true` for a delivery sent by `POST /webhooks/{webhookId}/test`.
            brand (None | Unset | UUID): The brand the event is about, by its id from `GET /brands`, or null when it is
                about none.
            sequence (int | Unset): A counter for the deliveries to this endpoint. Each delivery queued for it takes the
                next number. A redelivery or a replay is a new delivery, so it takes a new, higher number, and an old event sent
                again sorts after newer ones. Do not order events by it. Order them by `occurredAt`, which a redelivery keeps,
                and use `eventId` to drop repeats. Example: 1042.
            response_code (int | None | Unset): HTTP status your endpoint returned on the last attempt, if it answered.
            last_error (None | str | Unset): Why the last attempt failed. It is the transport or HTTP error we saw.
            payload (Any | Unset): The event body that was POSTed to your endpoint.
            last_attempt_at (datetime.datetime | None | Unset):
            delivered_at (datetime.datetime | None | Unset):
            updated_at (datetime.datetime | None | Unset): When the delivery record last changed, which is an attempt, in
                UTC.
     """

    id: UUID
    event_id: UUID
    event_type: str
    status: WebhookDeliveryStatus
    attempts: int
    created_at: datetime.datetime
    webhook_id: UUID | Unset = UNSET
    test: bool | Unset = UNSET
    brand: None | Unset | UUID = UNSET
    sequence: int | Unset = UNSET
    response_code: int | None | Unset = UNSET
    last_error: None | str | Unset = UNSET
    payload: Any | Unset = UNSET
    last_attempt_at: datetime.datetime | None | Unset = UNSET
    delivered_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        event_id = str(self.event_id)

        event_type = self.event_type

        status: str = self.status

        attempts = self.attempts

        created_at = self.created_at.isoformat()

        webhook_id: str | Unset = UNSET
        if not isinstance(self.webhook_id, Unset):
            webhook_id = str(self.webhook_id)

        test = self.test

        brand: None | str | Unset
        if isinstance(self.brand, Unset):
            brand = UNSET
        elif isinstance(self.brand, UUID):
            brand = str(self.brand)
        else:
            brand = self.brand

        sequence = self.sequence

        response_code: int | None | Unset
        if isinstance(self.response_code, Unset):
            response_code = UNSET
        else:
            response_code = self.response_code

        last_error: None | str | Unset
        if isinstance(self.last_error, Unset):
            last_error = UNSET
        else:
            last_error = self.last_error

        payload = self.payload

        last_attempt_at: None | str | Unset
        if isinstance(self.last_attempt_at, Unset):
            last_attempt_at = UNSET
        elif isinstance(self.last_attempt_at, datetime.datetime):
            last_attempt_at = self.last_attempt_at.isoformat()
        else:
            last_attempt_at = self.last_attempt_at

        delivered_at: None | str | Unset
        if isinstance(self.delivered_at, Unset):
            delivered_at = UNSET
        elif isinstance(self.delivered_at, datetime.datetime):
            delivered_at = self.delivered_at.isoformat()
        else:
            delivered_at = self.delivered_at

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "eventId": event_id,
            "eventType": event_type,
            "status": status,
            "attempts": attempts,
            "createdAt": created_at,
        })
        if webhook_id is not UNSET:
            field_dict["webhookId"] = webhook_id
        if test is not UNSET:
            field_dict["test"] = test
        if brand is not UNSET:
            field_dict["brand"] = brand
        if sequence is not UNSET:
            field_dict["sequence"] = sequence
        if response_code is not UNSET:
            field_dict["responseCode"] = response_code
        if last_error is not UNSET:
            field_dict["lastError"] = last_error
        if payload is not UNSET:
            field_dict["payload"] = payload
        if last_attempt_at is not UNSET:
            field_dict["lastAttemptAt"] = last_attempt_at
        if delivered_at is not UNSET:
            field_dict["deliveredAt"] = delivered_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        event_id = UUID(d.pop("eventId"))




        event_type = d.pop("eventType")

        status = check_webhook_delivery_status(d.pop("status"))




        attempts = d.pop("attempts")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        _webhook_id = d.pop("webhookId", UNSET)
        webhook_id: UUID | Unset
        if isinstance(_webhook_id,  Unset):
            webhook_id = UNSET
        else:
            webhook_id = UUID(_webhook_id)




        test = d.pop("test", UNSET)

        def _parse_brand(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                brand_type_0 = UUID(data)



                return brand_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        brand = _parse_brand(d.pop("brand", UNSET))


        sequence = d.pop("sequence", UNSET)

        def _parse_response_code(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        response_code = _parse_response_code(d.pop("responseCode", UNSET))


        def _parse_last_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_error = _parse_last_error(d.pop("lastError", UNSET))


        payload = d.pop("payload", UNSET)

        def _parse_last_attempt_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_attempt_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_attempt_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_attempt_at = _parse_last_attempt_at(d.pop("lastAttemptAt", UNSET))


        def _parse_delivered_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delivered_at_type_0 = datetime.datetime.fromisoformat(data)



                return delivered_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        delivered_at = _parse_delivered_at(d.pop("deliveredAt", UNSET))


        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))


        webhook_delivery = cls(
            id=id,
            event_id=event_id,
            event_type=event_type,
            status=status,
            attempts=attempts,
            created_at=created_at,
            webhook_id=webhook_id,
            test=test,
            brand=brand,
            sequence=sequence,
            response_code=response_code,
            last_error=last_error,
            payload=payload,
            last_attempt_at=last_attempt_at,
            delivered_at=delivered_at,
            updated_at=updated_at,
        )


        webhook_delivery.additional_properties = d
        return webhook_delivery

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
