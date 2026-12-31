from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_sms_activation_event_data_status import check_webhook_sms_activation_event_data_status
from ..models.webhook_sms_activation_event_data_status import WebhookSmsActivationEventDataStatus
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="WebhookSmsActivationEventData")



@_attrs_define
class WebhookSmsActivationEventData:
    """ 
        Attributes:
            id (UUID): The request's id, as `POST /sms/activation-requests` returned it. A suspension of an account that
                never asked carries the id of the record our team opened for it. Example: 3f2a1b0c-9d8e-4f7a-b6c5-d4e3f2a1b0c9.
            status (WebhookSmsActivationEventDataStatus): `active`: SMS is activated and you can send. `declined`: the
                request was declined; you may ask again. `suspended`: sending stops until our team reviews it. Messages to your
                mobile numbers are still delivered.
            reason (None | str): Why, written for you, on `declined` and `suspended`. Null on `active`.
            decided_at (datetime.datetime): When it was activated, declined or suspended.
     """

    id: UUID
    status: WebhookSmsActivationEventDataStatus
    reason: None | str
    decided_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        status: str = self.status

        reason: None | str
        reason = self.reason

        decided_at = self.decided_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "status": status,
            "reason": reason,
            "decidedAt": decided_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        status = check_webhook_sms_activation_event_data_status(d.pop("status"))




        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))


        decided_at = datetime.datetime.fromisoformat(d.pop("decidedAt"))




        webhook_sms_activation_event_data = cls(
            id=id,
            status=status,
            reason=reason,
            decided_at=decided_at,
        )


        webhook_sms_activation_event_data.additional_properties = d
        return webhook_sms_activation_event_data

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
