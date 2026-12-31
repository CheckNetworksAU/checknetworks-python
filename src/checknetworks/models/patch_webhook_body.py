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





T = TypeVar("T", bound="PatchWebhookBody")



@_attrs_define
class PatchWebhookBody:
    """ 
        Attributes:
            url (str | Unset): Same rules as when registering — `https` on port 443 or 8443, no credentials in the URL, and
                a host that already resolves to a public address.
            events (list[WebhookEventType] | Unset):
            is_active (bool | Unset):
            rotate_secret (bool | Unset):
            rotation_overlap_hours (int | Unset): With `rotateSecret`: how many hours the previous secret keeps signing
                deliveries alongside the new one. Default: 24.
            end_rotation_overlap (bool | Unset): `true` once your receiver checks the new secret: the previous one stops
                signing deliveries now. Does nothing outside a rotation window.
            filters (WebhookFilters | Unset): Limits an endpoint to some services or end users. We send an event about a
                service when its service is in `serviceIds` or its end user is in `endUserIds`. We send an event about no
                service or end user, such as an invoice, only when the endpoint names its type in `events`. `*` does not cover
                it. A ticket's events are about its end user, never its service, so a ticket with no end user counts as an event
                about neither. Empty lists, or no filters, mean every event the endpoint takes.
     """

    url: str | Unset = UNSET
    events: list[WebhookEventType] | Unset = UNSET
    is_active: bool | Unset = UNSET
    rotate_secret: bool | Unset = UNSET
    rotation_overlap_hours: int | Unset = 24
    end_rotation_overlap: bool | Unset = UNSET
    filters: WebhookFilters | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.webhook_filters import WebhookFilters # noqa: PLC0415
        url = self.url

        events: list[str] | Unset = UNSET
        if not isinstance(self.events, Unset):
            events = []
            for events_item_data in self.events:
                events_item: str = events_item_data
                events.append(events_item)



        is_active = self.is_active

        rotate_secret = self.rotate_secret

        rotation_overlap_hours = self.rotation_overlap_hours

        end_rotation_overlap = self.end_rotation_overlap

        filters: dict[str, Any] | Unset = UNSET
        if not isinstance(self.filters, Unset):
            filters = self.filters.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if url is not UNSET:
            field_dict["url"] = url
        if events is not UNSET:
            field_dict["events"] = events
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if rotate_secret is not UNSET:
            field_dict["rotateSecret"] = rotate_secret
        if rotation_overlap_hours is not UNSET:
            field_dict["rotationOverlapHours"] = rotation_overlap_hours
        if end_rotation_overlap is not UNSET:
            field_dict["endRotationOverlap"] = end_rotation_overlap
        if filters is not UNSET:
            field_dict["filters"] = filters

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_filters import WebhookFilters # noqa: PLC0415
        d = dict(src_dict)
        url = d.pop("url", UNSET)

        _events = d.pop("events", UNSET)
        events: list[WebhookEventType] | Unset = UNSET
        if _events is not UNSET:
            events = []
            for events_item_data in _events:
                events_item = check_webhook_event_type(events_item_data)



                events.append(events_item)


        is_active = d.pop("isActive", UNSET)

        rotate_secret = d.pop("rotateSecret", UNSET)

        rotation_overlap_hours = d.pop("rotationOverlapHours", UNSET)

        end_rotation_overlap = d.pop("endRotationOverlap", UNSET)

        _filters = d.pop("filters", UNSET)
        filters: WebhookFilters | Unset
        if isinstance(_filters,  Unset):
            filters = UNSET
        else:
            filters = WebhookFilters.from_dict(_filters)




        patch_webhook_body = cls(
            url=url,
            events=events,
            is_active=is_active,
            rotate_secret=rotate_secret,
            rotation_overlap_hours=rotation_overlap_hours,
            end_rotation_overlap=end_rotation_overlap,
            filters=filters,
        )


        patch_webhook_body.additional_properties = d
        return patch_webhook_body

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
