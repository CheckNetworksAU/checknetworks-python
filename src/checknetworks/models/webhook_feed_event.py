from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="WebhookFeedEvent")



@_attrs_define
class WebhookFeedEvent:
    """ One event from the feed (`GET /events`). It has the body a delivery of it
    carries, with the same `eventId`. A handler that de-duplicates on
    `eventId` treats a feed event and a delivery of it as one. `sequence` is
    `null`, because each endpoint numbers its own deliveries. We keep it for
    30 days, and only when one of your endpoints subscribed to it.

        Attributes:
            event_id (UUID): The event's id, as every delivery of it carries.
            event_type (str): The event type, as `GET /webhooks/event-types` lists them. Example: ticket.replied.
            occurred_at (datetime.datetime): When the event happened, in UTC.
            sequence (None): Always `null` in the feed. A delivery carries its endpoint's sequence.
            api_version (str): The API version the event's `data` follows. It is `2`, as in the `/v2` paths. Within a
                version we only ever add fields to an event. Ignore fields you do not know. Example: 2.
            livemode (bool): `false` when the event comes from the sandbox. You can send both to one endpoint and tell them
                apart.
            test (bool): `true` for a delivery you asked for with `POST /webhooks/{webhookId}/test`. It is a ping, or a
                sample event whose `data` describes nothing real. Do not act on it.
            account_id (None | str): The account the event belongs to, as `clientNumber` on `GET /account`. A delivery to an
                endpoint that a key limited to one end user registered leaves it out, tests, redeliveries and replays included.
                Example: 840100.
            resource_url (None | str): Where to read the current state of what the event is about. Events can arrive late or
                out of order. Re-read it rather than trusting the event alone. Null when there is no single resource to read,
                and on a test. Example: https://api.checknetworks.tools/v2/data/services/AVC000123456789.
            data (Any): The event's `data`, as the event's own schema under `webhooks` describes it.
            brand (None | Unset | UUID): The brand the event is about, by its id from `GET /brands`. Null when it is about
                no brand, such as our own invoice to you, or about several. A delivery to an endpoint that a key limited to one
                end user registered leaves it out. Example: 0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10.
     """

    event_id: UUID
    event_type: str
    occurred_at: datetime.datetime
    sequence: None
    api_version: str
    livemode: bool
    test: bool
    account_id: None | str
    resource_url: None | str
    data: Any
    brand: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        event_id = str(self.event_id)

        event_type = self.event_type

        occurred_at = self.occurred_at.isoformat()

        sequence: None
        sequence = self.sequence

        api_version = self.api_version

        livemode = self.livemode

        test = self.test

        account_id: None | str
        account_id = self.account_id

        resource_url: None | str
        resource_url = self.resource_url

        data = self.data

        brand: None | str | Unset
        if isinstance(self.brand, Unset):
            brand = UNSET
        elif isinstance(self.brand, UUID):
            brand = str(self.brand)
        else:
            brand = self.brand


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "eventId": event_id,
            "eventType": event_type,
            "occurredAt": occurred_at,
            "sequence": sequence,
            "apiVersion": api_version,
            "livemode": livemode,
            "test": test,
            "accountId": account_id,
            "resourceUrl": resource_url,
            "data": data,
        })
        if brand is not UNSET:
            field_dict["brand"] = brand

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        event_id = UUID(d.pop("eventId"))




        event_type = d.pop("eventType")

        occurred_at = datetime.datetime.fromisoformat(d.pop("occurredAt"))




        def _parse_sequence(data: object) -> None:
            if data is None:
                return data
            return cast(None, data)

        sequence = _parse_sequence(d.pop("sequence"))


        api_version = d.pop("apiVersion")

        livemode = d.pop("livemode")

        test = d.pop("test")

        def _parse_account_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        account_id = _parse_account_id(d.pop("accountId"))


        def _parse_resource_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        resource_url = _parse_resource_url(d.pop("resourceUrl"))


        data = d.pop("data")

        def _parse_brand(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_event_brand_id_type_0 = UUID(data)



                return componentsschemas_event_brand_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        brand = _parse_brand(d.pop("brand", UNSET))


        webhook_feed_event = cls(
            event_id=event_id,
            event_type=event_type,
            occurred_at=occurred_at,
            sequence=sequence,
            api_version=api_version,
            livemode=livemode,
            test=test,
            account_id=account_id,
            resource_url=resource_url,
            data=data,
            brand=brand,
        )


        webhook_feed_event.additional_properties = d
        return webhook_feed_event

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
