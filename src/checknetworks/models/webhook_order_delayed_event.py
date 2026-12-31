from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_order_delayed_event_event_type import check_webhook_order_delayed_event_event_type
from ..models.webhook_order_delayed_event_event_type import WebhookOrderDelayedEventEventType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.webhook_order_delayed_event_data import WebhookOrderDelayedEventData





T = TypeVar("T", bound="WebhookOrderDelayedEvent")



@_attrs_define
class WebhookOrderDelayedEvent:
    """ The delivery envelope for `order.delayed`. `data.delayedBy` says whose delay it is.

    `wholesaler`: an order held for a later submit time. We send it when the hold starts and when its time changes. We
    also send it when we hold the order for you at its time because it could not be sent (`heldForAction`). We have not
    sent the order to the carrier, so it is named by its PND in `delayedOrderId`. Once it is sent, `order.statusChanged`
    follows as for any order. A cancelled held order is announced there under its PND. A booked disconnection never
    sends this event. Nor does an order you sent that the carrier asked us to try again. That order is in progress, and
    we resend it ourselves.

    `carrier`: the carrier has pushed back the completion of an order we sent, on NBN or Opticomm. The order is named by
    its carrier id in `orderId`, as `/data/orders` names it, and `plannedCompletionDate` has the carrier's new date when
    it gives one. The order stays in progress, and `order.statusChanged` follows when it completes or ends.

        Attributes:
            event_id (UUID): Unique for each event we emit. One emit shares one id across all your endpoints. Use it to
                deduplicate.
            event_type (WebhookOrderDelayedEventEventType):
            occurred_at (datetime.datetime):
            sequence (int): A counter for the deliveries to this endpoint. Each delivery queued for it takes the next
                number. A redelivery or a replay is a new delivery, so it takes a new, higher number, and an old event sent
                again sorts after newer ones. Do not order events by it. Order them by `occurredAt`, which a redelivery keeps,
                and use `eventId` to drop repeats. Example: 1042.
            data (WebhookOrderDelayedEventData):
            api_version (str | Unset): The API version the event's `data` follows. It is `2`, as in the `/v2` paths. Within
                a version we only ever add fields to an event. Ignore fields you do not know. Example: 2.
            livemode (bool | Unset): `false` when the event comes from the sandbox. You can send both to one endpoint and
                tell them apart.
            test (bool | Unset): `true` for a delivery you asked for with `POST /webhooks/{webhookId}/test`. It is a ping,
                or a sample event whose `data` describes nothing real. Do not act on it.
            account_id (None | str | Unset): The account the event belongs to, as `clientNumber` on `GET /account`. A
                delivery to an endpoint that a key limited to one end user registered leaves it out, tests, redeliveries and
                replays included. Example: 840100.
            brand (None | Unset | UUID): The brand the event is about, by its id from `GET /brands`. Null when it is about
                no brand, such as our own invoice to you, or about several. A delivery to an endpoint that a key limited to one
                end user registered leaves it out. Example: 0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10.
            resource_url (None | str | Unset): Where to read the current state of what the event is about. Events can arrive
                late or out of order. Re-read it rather than trusting the event alone. Null when there is no single resource to
                read, and on a test. Example: https://api.checknetworks.tools/v2/data/services/AVC000123456789.
     """

    event_id: UUID
    event_type: WebhookOrderDelayedEventEventType
    occurred_at: datetime.datetime
    sequence: int
    data: WebhookOrderDelayedEventData
    api_version: str | Unset = UNSET
    livemode: bool | Unset = UNSET
    test: bool | Unset = UNSET
    account_id: None | str | Unset = UNSET
    brand: None | Unset | UUID = UNSET
    resource_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.webhook_order_delayed_event_data import WebhookOrderDelayedEventData # noqa: PLC0415
        event_id = str(self.event_id)

        event_type: str = self.event_type

        occurred_at = self.occurred_at.isoformat()

        sequence = self.sequence

        data = self.data.to_dict()

        api_version = self.api_version

        livemode = self.livemode

        test = self.test

        account_id: None | str | Unset
        if isinstance(self.account_id, Unset):
            account_id = UNSET
        else:
            account_id = self.account_id

        brand: None | str | Unset
        if isinstance(self.brand, Unset):
            brand = UNSET
        elif isinstance(self.brand, UUID):
            brand = str(self.brand)
        else:
            brand = self.brand

        resource_url: None | str | Unset
        if isinstance(self.resource_url, Unset):
            resource_url = UNSET
        else:
            resource_url = self.resource_url


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "eventId": event_id,
            "eventType": event_type,
            "occurredAt": occurred_at,
            "sequence": sequence,
            "data": data,
        })
        if api_version is not UNSET:
            field_dict["apiVersion"] = api_version
        if livemode is not UNSET:
            field_dict["livemode"] = livemode
        if test is not UNSET:
            field_dict["test"] = test
        if account_id is not UNSET:
            field_dict["accountId"] = account_id
        if brand is not UNSET:
            field_dict["brand"] = brand
        if resource_url is not UNSET:
            field_dict["resourceUrl"] = resource_url

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_order_delayed_event_data import WebhookOrderDelayedEventData # noqa: PLC0415
        d = dict(src_dict)
        event_id = UUID(d.pop("eventId"))




        event_type = check_webhook_order_delayed_event_event_type(d.pop("eventType"))




        occurred_at = datetime.datetime.fromisoformat(d.pop("occurredAt"))




        sequence = d.pop("sequence")

        data = WebhookOrderDelayedEventData.from_dict(d.pop("data"))




        api_version = d.pop("apiVersion", UNSET)

        livemode = d.pop("livemode", UNSET)

        test = d.pop("test", UNSET)

        def _parse_account_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account_id = _parse_account_id(d.pop("accountId", UNSET))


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


        def _parse_resource_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        resource_url = _parse_resource_url(d.pop("resourceUrl", UNSET))


        webhook_order_delayed_event = cls(
            event_id=event_id,
            event_type=event_type,
            occurred_at=occurred_at,
            sequence=sequence,
            data=data,
            api_version=api_version,
            livemode=livemode,
            test=test,
            account_id=account_id,
            brand=brand,
            resource_url=resource_url,
        )


        webhook_order_delayed_event.additional_properties = d
        return webhook_order_delayed_event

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
