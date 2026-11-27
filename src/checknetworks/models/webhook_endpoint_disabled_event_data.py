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






T = TypeVar("T", bound="WebhookEndpointDisabledEventData")



@_attrs_define
class WebhookEndpointDisabledEventData:
    """ 
        Attributes:
            webhook_id (UUID): The endpoint turned off: its public id, as `GET /webhooks` names it and `GET
                /webhooks/{webhookId}` takes it. Example: 3f2c8a1e-6b4d-4c9a-8e7f-1a2b3c4d5e6f.
            url (str):  Example: https://example.com/hooks/checknetworks.
            consecutive_failures (int):  Example: 20.
            disabled_at (datetime.datetime):
            last_error (None | str | Unset): Why its last delivery failed. Example: Endpoint answered HTTP 503..
     """

    webhook_id: UUID
    url: str
    consecutive_failures: int
    disabled_at: datetime.datetime
    last_error: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        webhook_id = str(self.webhook_id)

        url = self.url

        consecutive_failures = self.consecutive_failures

        disabled_at = self.disabled_at.isoformat()

        last_error: None | str | Unset
        if isinstance(self.last_error, Unset):
            last_error = UNSET
        else:
            last_error = self.last_error


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "webhookId": webhook_id,
            "url": url,
            "consecutiveFailures": consecutive_failures,
            "disabledAt": disabled_at,
        })
        if last_error is not UNSET:
            field_dict["lastError"] = last_error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        webhook_id = UUID(d.pop("webhookId"))




        url = d.pop("url")

        consecutive_failures = d.pop("consecutiveFailures")

        disabled_at = datetime.datetime.fromisoformat(d.pop("disabledAt"))




        def _parse_last_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_error = _parse_last_error(d.pop("lastError", UNSET))


        webhook_endpoint_disabled_event_data = cls(
            webhook_id=webhook_id,
            url=url,
            consecutive_failures=consecutive_failures,
            disabled_at=disabled_at,
            last_error=last_error,
        )


        webhook_endpoint_disabled_event_data.additional_properties = d
        return webhook_endpoint_disabled_event_data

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
