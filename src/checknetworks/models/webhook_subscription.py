from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_event_type import check_webhook_event_type
from ..models.webhook_event_type import WebhookEventType
from ..models.webhook_subscription_disabled_reason_type_1 import check_webhook_subscription_disabled_reason_type_1
from ..models.webhook_subscription_disabled_reason_type_1 import WebhookSubscriptionDisabledReasonType1
from ..models.webhook_subscription_disabled_reason_type_2_type_1 import check_webhook_subscription_disabled_reason_type_2_type_1
from ..models.webhook_subscription_disabled_reason_type_2_type_1 import WebhookSubscriptionDisabledReasonType2Type1
from ..models.webhook_subscription_disabled_reason_type_3_type_1 import check_webhook_subscription_disabled_reason_type_3_type_1
from ..models.webhook_subscription_disabled_reason_type_3_type_1 import WebhookSubscriptionDisabledReasonType3Type1
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.webhook_filters import WebhookFilters





T = TypeVar("T", bound="WebhookSubscription")



@_attrs_define
class WebhookSubscription:
    """ A registered webhook endpoint. We return the signing secret once, at registration or rotation. You cannot read it
    afterwards. An endpoint a key limited to one end user registers belongs to that end user. It gets only that end
    user's SMS and fax events. Under `/webhooks` only keys for that end user see it. You can list and remove it with
    `/end-users/{endUser}/webhooks`.

        Attributes:
            id (UUID): The endpoint's id, as `/webhooks/{webhookId}` takes it. Opaque. Example:
                0192f0c4-5b7e-7c1a-9d3e-2f6a8b4c1d21.
            url (str): Your HTTPS endpoint. It must resolve to a public address, on port 443 or 8443. Example:
                https://example.com/hooks/checknetworks.
            events (list[WebhookEventType]): Subscribed event types, or `["*"]` for all events.
            is_active (bool): We disable an endpoint automatically after 20 consecutive dead deliveries. Each delivery is 6
                attempts over about 8.6 hours. While the endpoint is disabled, we still record events as `dead` deliveries with
                zero attempts. We do not drop them. Re-enable with a PATCH once your endpoint is healthy, then replay dead
                deliveries to catch up.
            brand (None | Unset | UUID): The one brand whose events the endpoint gets, by its id from `GET /brands`. Null
                for an endpoint that gets every event.
            filters (WebhookFilters | Unset): Limits an endpoint to some services or end users. We send an event about a
                service when its service is in `serviceIds` or its end user is in `endUserIds`. We send an event about no
                service or end user, such as an invoice, only when the endpoint names its type in `events`. `*` does not cover
                it. A ticket's events are about its end user, never its service, so a ticket with no end user counts as an event
                about neither. Empty lists, or no filters, mean every event the endpoint takes.
            consecutive_failures (int | Unset): Dead deliveries in a row. We disable the endpoint automatically at 20. The
                count resets to zero on a successful delivery or a re-enable. The dead deliveries themselves stay in the
                delivery history.
            disabled_at (datetime.datetime | None | Unset):
            disabled_reason (None | Unset | WebhookSubscriptionDisabledReasonType1 |
                WebhookSubscriptionDisabledReasonType2Type1 | WebhookSubscriptionDisabledReasonType3Type1): Why the endpoint is
                off. `auto` means 20 dead deliveries in a row. `manual` means you turned it off. Null while it is on.
            last_delivered_at (datetime.datetime | None | Unset): When a delivery last succeeded, or null if none has.
            last_error (None | str | Unset): Why the latest dead delivery failed. Cleared by the next successful delivery.
                Example: Endpoint answered HTTP 503..
            previous_secret_expires_at (datetime.datetime | None | Unset): After a secret rotation, when the previous secret
                stops signing deliveries. Null when no rotation window is open.
            created_at (datetime.datetime | Unset):
            updated_at (datetime.datetime | None | Unset): When the endpoint last changed, in UTC.
     """

    id: UUID
    url: str
    events: list[WebhookEventType]
    is_active: bool
    brand: None | Unset | UUID = UNSET
    filters: WebhookFilters | Unset = UNSET
    consecutive_failures: int | Unset = UNSET
    disabled_at: datetime.datetime | None | Unset = UNSET
    disabled_reason: None | Unset | WebhookSubscriptionDisabledReasonType1 | WebhookSubscriptionDisabledReasonType2Type1 | WebhookSubscriptionDisabledReasonType3Type1 = UNSET
    last_delivered_at: datetime.datetime | None | Unset = UNSET
    last_error: None | str | Unset = UNSET
    previous_secret_expires_at: datetime.datetime | None | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.webhook_filters import WebhookFilters # noqa: PLC0415
        id = str(self.id)

        url = self.url

        events = []
        for events_item_data in self.events:
            events_item: str = events_item_data
            events.append(events_item)



        is_active = self.is_active

        brand: None | str | Unset
        if isinstance(self.brand, Unset):
            brand = UNSET
        elif isinstance(self.brand, UUID):
            brand = str(self.brand)
        else:
            brand = self.brand

        filters: dict[str, Any] | Unset = UNSET
        if not isinstance(self.filters, Unset):
            filters = self.filters.to_dict()

        consecutive_failures = self.consecutive_failures

        disabled_at: None | str | Unset
        if isinstance(self.disabled_at, Unset):
            disabled_at = UNSET
        elif isinstance(self.disabled_at, datetime.datetime):
            disabled_at = self.disabled_at.isoformat()
        else:
            disabled_at = self.disabled_at

        disabled_reason: None | str | Unset
        if isinstance(self.disabled_reason, Unset):
            disabled_reason = UNSET
        elif isinstance(self.disabled_reason, str):
            disabled_reason = self.disabled_reason
        elif isinstance(self.disabled_reason, str):
            disabled_reason = self.disabled_reason
        elif isinstance(self.disabled_reason, str):
            disabled_reason = self.disabled_reason
        else:
            disabled_reason = self.disabled_reason

        last_delivered_at: None | str | Unset
        if isinstance(self.last_delivered_at, Unset):
            last_delivered_at = UNSET
        elif isinstance(self.last_delivered_at, datetime.datetime):
            last_delivered_at = self.last_delivered_at.isoformat()
        else:
            last_delivered_at = self.last_delivered_at

        last_error: None | str | Unset
        if isinstance(self.last_error, Unset):
            last_error = UNSET
        else:
            last_error = self.last_error

        previous_secret_expires_at: None | str | Unset
        if isinstance(self.previous_secret_expires_at, Unset):
            previous_secret_expires_at = UNSET
        elif isinstance(self.previous_secret_expires_at, datetime.datetime):
            previous_secret_expires_at = self.previous_secret_expires_at.isoformat()
        else:
            previous_secret_expires_at = self.previous_secret_expires_at

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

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
            "url": url,
            "events": events,
            "isActive": is_active,
        })
        if brand is not UNSET:
            field_dict["brand"] = brand
        if filters is not UNSET:
            field_dict["filters"] = filters
        if consecutive_failures is not UNSET:
            field_dict["consecutiveFailures"] = consecutive_failures
        if disabled_at is not UNSET:
            field_dict["disabledAt"] = disabled_at
        if disabled_reason is not UNSET:
            field_dict["disabledReason"] = disabled_reason
        if last_delivered_at is not UNSET:
            field_dict["lastDeliveredAt"] = last_delivered_at
        if last_error is not UNSET:
            field_dict["lastError"] = last_error
        if previous_secret_expires_at is not UNSET:
            field_dict["previousSecretExpiresAt"] = previous_secret_expires_at
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_filters import WebhookFilters # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        url = d.pop("url")

        events = []
        _events = d.pop("events")
        for events_item_data in (_events):
            events_item = check_webhook_event_type(events_item_data)



            events.append(events_item)


        is_active = d.pop("isActive")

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


        _filters = d.pop("filters", UNSET)
        filters: WebhookFilters | Unset
        if isinstance(_filters,  Unset):
            filters = UNSET
        else:
            filters = WebhookFilters.from_dict(_filters)




        consecutive_failures = d.pop("consecutiveFailures", UNSET)

        def _parse_disabled_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disabled_at_type_0 = datetime.datetime.fromisoformat(data)



                return disabled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        disabled_at = _parse_disabled_at(d.pop("disabledAt", UNSET))


        def _parse_disabled_reason(data: object) -> None | Unset | WebhookSubscriptionDisabledReasonType1 | WebhookSubscriptionDisabledReasonType2Type1 | WebhookSubscriptionDisabledReasonType3Type1:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disabled_reason_type_1 = check_webhook_subscription_disabled_reason_type_1(data)



                return disabled_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disabled_reason_type_2_type_1 = check_webhook_subscription_disabled_reason_type_2_type_1(data)



                return disabled_reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disabled_reason_type_3_type_1 = check_webhook_subscription_disabled_reason_type_3_type_1(data)



                return disabled_reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WebhookSubscriptionDisabledReasonType1 | WebhookSubscriptionDisabledReasonType2Type1 | WebhookSubscriptionDisabledReasonType3Type1, data)

        disabled_reason = _parse_disabled_reason(d.pop("disabledReason", UNSET))


        def _parse_last_delivered_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_delivered_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_delivered_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_delivered_at = _parse_last_delivered_at(d.pop("lastDeliveredAt", UNSET))


        def _parse_last_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_error = _parse_last_error(d.pop("lastError", UNSET))


        def _parse_previous_secret_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_secret_expires_at_type_0 = datetime.datetime.fromisoformat(data)



                return previous_secret_expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        previous_secret_expires_at = _parse_previous_secret_expires_at(d.pop("previousSecretExpiresAt", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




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


        webhook_subscription = cls(
            id=id,
            url=url,
            events=events,
            is_active=is_active,
            brand=brand,
            filters=filters,
            consecutive_failures=consecutive_failures,
            disabled_at=disabled_at,
            disabled_reason=disabled_reason,
            last_delivered_at=last_delivered_at,
            last_error=last_error,
            previous_secret_expires_at=previous_secret_expires_at,
            created_at=created_at,
            updated_at=updated_at,
        )


        webhook_subscription.additional_properties = d
        return webhook_subscription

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
