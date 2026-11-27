from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_voice_recording_event_data_direction_type_1 import check_webhook_voice_recording_event_data_direction_type_1
from ..models.webhook_voice_recording_event_data_direction_type_1 import WebhookVoiceRecordingEventDataDirectionType1
from ..models.webhook_voice_recording_event_data_direction_type_2_type_1 import check_webhook_voice_recording_event_data_direction_type_2_type_1
from ..models.webhook_voice_recording_event_data_direction_type_2_type_1 import WebhookVoiceRecordingEventDataDirectionType2Type1
from ..models.webhook_voice_recording_event_data_direction_type_3_type_1 import check_webhook_voice_recording_event_data_direction_type_3_type_1
from ..models.webhook_voice_recording_event_data_direction_type_3_type_1 import WebhookVoiceRecordingEventDataDirectionType3Type1
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="WebhookVoiceRecordingEventData")



@_attrs_define
class WebhookVoiceRecordingEventData:
    """ 
        Attributes:
            recording_id (UUID): The recording's public id, for `GET /voice/recordings/{id}`.
            service_id (None | str): The trunk the call was on, by its SIP username. It is the `sipUsername` `GET /trunks`
                returns and the `serviceId` the trunk events carry.
            duration_seconds (int):
            recorded_at (datetime.datetime):
            cgrid (None | str | Unset): The call the recording belongs to, as `GET /voice/cdrs/{cgrid}` names it.
            direction (None | Unset | WebhookVoiceRecordingEventDataDirectionType1 |
                WebhookVoiceRecordingEventDataDirectionType2Type1 | WebhookVoiceRecordingEventDataDirectionType3Type1):
     """

    recording_id: UUID
    service_id: None | str
    duration_seconds: int
    recorded_at: datetime.datetime
    cgrid: None | str | Unset = UNSET
    direction: None | Unset | WebhookVoiceRecordingEventDataDirectionType1 | WebhookVoiceRecordingEventDataDirectionType2Type1 | WebhookVoiceRecordingEventDataDirectionType3Type1 = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        recording_id = str(self.recording_id)

        service_id: None | str
        service_id = self.service_id

        duration_seconds = self.duration_seconds

        recorded_at = self.recorded_at.isoformat()

        cgrid: None | str | Unset
        if isinstance(self.cgrid, Unset):
            cgrid = UNSET
        else:
            cgrid = self.cgrid

        direction: None | str | Unset
        if isinstance(self.direction, Unset):
            direction = UNSET
        elif isinstance(self.direction, str):
            direction = self.direction
        elif isinstance(self.direction, str):
            direction = self.direction
        elif isinstance(self.direction, str):
            direction = self.direction
        else:
            direction = self.direction


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "recordingId": recording_id,
            "serviceId": service_id,
            "durationSeconds": duration_seconds,
            "recordedAt": recorded_at,
        })
        if cgrid is not UNSET:
            field_dict["cgrid"] = cgrid
        if direction is not UNSET:
            field_dict["direction"] = direction

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        recording_id = UUID(d.pop("recordingId"))




        def _parse_service_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_id = _parse_service_id(d.pop("serviceId"))


        duration_seconds = d.pop("durationSeconds")

        recorded_at = datetime.datetime.fromisoformat(d.pop("recordedAt"))




        def _parse_cgrid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cgrid = _parse_cgrid(d.pop("cgrid", UNSET))


        def _parse_direction(data: object) -> None | Unset | WebhookVoiceRecordingEventDataDirectionType1 | WebhookVoiceRecordingEventDataDirectionType2Type1 | WebhookVoiceRecordingEventDataDirectionType3Type1:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                direction_type_1 = check_webhook_voice_recording_event_data_direction_type_1(data)



                return direction_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                direction_type_2_type_1 = check_webhook_voice_recording_event_data_direction_type_2_type_1(data)



                return direction_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                direction_type_3_type_1 = check_webhook_voice_recording_event_data_direction_type_3_type_1(data)



                return direction_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WebhookVoiceRecordingEventDataDirectionType1 | WebhookVoiceRecordingEventDataDirectionType2Type1 | WebhookVoiceRecordingEventDataDirectionType3Type1, data)

        direction = _parse_direction(d.pop("direction", UNSET))


        webhook_voice_recording_event_data = cls(
            recording_id=recording_id,
            service_id=service_id,
            duration_seconds=duration_seconds,
            recorded_at=recorded_at,
            cgrid=cgrid,
            direction=direction,
        )


        webhook_voice_recording_event_data.additional_properties = d
        return webhook_voice_recording_event_data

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
