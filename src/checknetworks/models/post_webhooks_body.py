from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_event_type import check_webhook_event_type
from ..models.webhook_event_type import WebhookEventType
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.webhook_filters import WebhookFilters





T = TypeVar("T", bound="PostWebhooksBody")



@_attrs_define
class PostWebhooksBody:
    """ 
        Attributes:
            url (str):  Example: https://example.com/hooks/checknetworks.
            events (list[WebhookEventType]):
            filters (WebhookFilters | Unset): Limits an endpoint to some services or end users. We send an event about a
                service when its service is in `serviceIds` or its end user is in `endUserIds`. We send an event about no
                service or end user, such as an invoice, only when the endpoint names its type in `events`. `*` does not cover
                it. A ticket's events are about its end user, never its service, so a ticket with no end user counts as an event
                about neither. Empty lists, or no filters, mean every event the endpoint takes.
     """

    url: str
    events: list[WebhookEventType]
    filters: WebhookFilters | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.webhook_filters import WebhookFilters # noqa: PLC0415
        url = self.url

        events = []
        for events_item_data in self.events:
            events_item: str = events_item_data
            events.append(events_item)



        filters: dict[str, Any] | Unset = UNSET
        if not isinstance(self.filters, Unset):
            filters = self.filters.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "url": url,
            "events": events,
        })
        if filters is not UNSET:
            field_dict["filters"] = filters

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_filters import WebhookFilters # noqa: PLC0415
        d = dict(src_dict)
        url = d.pop("url")

        events = []
        _events = d.pop("events")
        for events_item_data in (_events):
            events_item = check_webhook_event_type(events_item_data)



            events.append(events_item)


        _filters = d.pop("filters", UNSET)
        filters: WebhookFilters | Unset
        if isinstance(_filters,  Unset):
            filters = UNSET
        else:
            filters = WebhookFilters.from_dict(_filters)




        post_webhooks_body = cls(
            url=url,
            events=events,
            filters=filters,
        )


        post_webhooks_body.additional_properties = d
        return post_webhooks_body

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
