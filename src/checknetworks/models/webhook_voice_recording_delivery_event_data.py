from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_voice_recording_delivery_event_data_kind import check_webhook_voice_recording_delivery_event_data_kind
from ..models.webhook_voice_recording_delivery_event_data_kind import WebhookVoiceRecordingDeliveryEventDataKind
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="WebhookVoiceRecordingDeliveryEventData")



@_attrs_define
class WebhookVoiceRecordingDeliveryEventData:
    """ 
        Attributes:
            kind (WebhookVoiceRecordingDeliveryEventDataKind):
            target (str): Where the copies go, as `s3://bucket/folder` or `sftp://user@host/folder`. Never a secret.
            failing_since (datetime.datetime): When the copies started failing.
            reason (str | Unset): `failing` only: why the copy that started it did not land.
            last_delivered_at (datetime.datetime | None | Unset): `failing` only: when the last copy landed, or null if none
                has.
            recovered_at (datetime.datetime | Unset): `recovered` only: when a copy landed again.
     """

    kind: WebhookVoiceRecordingDeliveryEventDataKind
    target: str
    failing_since: datetime.datetime
    reason: str | Unset = UNSET
    last_delivered_at: datetime.datetime | None | Unset = UNSET
    recovered_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        target = self.target

        failing_since = self.failing_since.isoformat()

        reason = self.reason

        last_delivered_at: None | str | Unset
        if isinstance(self.last_delivered_at, Unset):
            last_delivered_at = UNSET
        elif isinstance(self.last_delivered_at, datetime.datetime):
            last_delivered_at = self.last_delivered_at.isoformat()
        else:
            last_delivered_at = self.last_delivered_at

        recovered_at: str | Unset = UNSET
        if not isinstance(self.recovered_at, Unset):
            recovered_at = self.recovered_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "kind": kind,
            "target": target,
            "failingSince": failing_since,
        })
        if reason is not UNSET:
            field_dict["reason"] = reason
        if last_delivered_at is not UNSET:
            field_dict["lastDeliveredAt"] = last_delivered_at
        if recovered_at is not UNSET:
            field_dict["recoveredAt"] = recovered_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = check_webhook_voice_recording_delivery_event_data_kind(d.pop("kind"))




        target = d.pop("target")

        failing_since = datetime.datetime.fromisoformat(d.pop("failingSince"))




        reason = d.pop("reason", UNSET)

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


        _recovered_at = d.pop("recoveredAt", UNSET)
        recovered_at: datetime.datetime | Unset
        if isinstance(_recovered_at,  Unset):
            recovered_at = UNSET
        else:
            recovered_at = datetime.datetime.fromisoformat(_recovered_at)




        webhook_voice_recording_delivery_event_data = cls(
            kind=kind,
            target=target,
            failing_since=failing_since,
            reason=reason,
            last_delivered_at=last_delivered_at,
            recovered_at=recovered_at,
        )


        webhook_voice_recording_delivery_event_data.additional_properties = d
        return webhook_voice_recording_delivery_event_data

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
