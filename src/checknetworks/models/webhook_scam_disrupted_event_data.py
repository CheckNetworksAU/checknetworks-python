from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_scam_disrupted_event_data_channel import check_webhook_scam_disrupted_event_data_channel
from ..models.webhook_scam_disrupted_event_data_channel import WebhookScamDisruptedEventDataChannel
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="WebhookScamDisruptedEventData")



@_attrs_define
class WebhookScamDisruptedEventData:
    """ 
        Attributes:
            id (UUID): Our id for these tries. Example: 6e1f0a2b-3c4d-4e5f-8a9b-0c1d2e3f4a5b.
            channel (WebhookScamDisruptedEventDataChannel): What we stopped.
            scam_number (str): The number used in scams, with its country code and no plus. Example: 61491570156.
            service (None | str): The trunk the calls came from. Null for an SMS, and for a call from no trunk. Example:
                Front desk trunk.
            from_ (None | str): The caller ID or SMS sender your service used. Null when there was none, or for a call one
                of your numbers was forwarding. Example: 61255501234.
            end_user (None | str): The end user's number, or null when we don't know which end user it was. Example: 100042.
            tries (int): How many calls or messages we stopped. Example: 3.
            first_tried_at (datetime.datetime): When the first was tried.
            last_tried_at (datetime.datetime): When the last was tried.
     """

    id: UUID
    channel: WebhookScamDisruptedEventDataChannel
    scam_number: str
    service: None | str
    from_: None | str
    end_user: None | str
    tries: int
    first_tried_at: datetime.datetime
    last_tried_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        channel: str = self.channel

        scam_number = self.scam_number

        service: None | str
        service = self.service

        from_: None | str
        from_ = self.from_

        end_user: None | str
        end_user = self.end_user

        tries = self.tries

        first_tried_at = self.first_tried_at.isoformat()

        last_tried_at = self.last_tried_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "channel": channel,
            "scamNumber": scam_number,
            "service": service,
            "from": from_,
            "endUser": end_user,
            "tries": tries,
            "firstTriedAt": first_tried_at,
            "lastTriedAt": last_tried_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        channel = check_webhook_scam_disrupted_event_data_channel(d.pop("channel"))




        scam_number = d.pop("scamNumber")

        def _parse_service(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service = _parse_service(d.pop("service"))


        def _parse_from_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        from_ = _parse_from_(d.pop("from"))


        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        tries = d.pop("tries")

        first_tried_at = datetime.datetime.fromisoformat(d.pop("firstTriedAt"))




        last_tried_at = datetime.datetime.fromisoformat(d.pop("lastTriedAt"))




        webhook_scam_disrupted_event_data = cls(
            id=id,
            channel=channel,
            scam_number=scam_number,
            service=service,
            from_=from_,
            end_user=end_user,
            tries=tries,
            first_tried_at=first_tried_at,
            last_tried_at=last_tried_at,
        )


        webhook_scam_disrupted_event_data.additional_properties = d
        return webhook_scam_disrupted_event_data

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
