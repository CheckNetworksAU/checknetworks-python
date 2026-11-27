from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.voice_recording_direction_type_1 import check_voice_recording_direction_type_1
from ..models.voice_recording_direction_type_1 import VoiceRecordingDirectionType1
from ..models.voice_recording_direction_type_2_type_1 import check_voice_recording_direction_type_2_type_1
from ..models.voice_recording_direction_type_2_type_1 import VoiceRecordingDirectionType2Type1
from ..models.voice_recording_direction_type_3_type_1 import check_voice_recording_direction_type_3_type_1
from ..models.voice_recording_direction_type_3_type_1 import VoiceRecordingDirectionType3Type1
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="GetCallRecordingResponse200Result")



@_attrs_define
class GetCallRecordingResponse200Result:
    """ 
        Attributes:
            id (UUID | Unset): The recording's public id; fetch it with `GET /voice/recordings/{id}`. Example:
                5a7c1e93-2d4b-4f86-9e0a-b3c6d8f1a274.
            cgrid (None | str | Unset): The call's id in `GET /voice/cdrs/{cgrid}`.
            trunk (None | str | Unset): The sipUsername of the trunk the call was on.
            direction (None | Unset | VoiceRecordingDirectionType1 | VoiceRecordingDirectionType2Type1 |
                VoiceRecordingDirectionType3Type1):
            trigger (None | str | Unset): What started the recording, such as the trunk's always-on setting or an on-demand
                request.
            caller_id_number (None | str | Unset):
            caller_id_name (None | str | Unset):
            duration_seconds (int | Unset):
            recorded_at (datetime.datetime | None | Unset):
            retention_expires_at (datetime.datetime | None | Unset): When the recording is deleted under the retention
                period.
            download_url (str | Unset): The audio file. Works for 5 minutes.
            download_url_expires_at (datetime.datetime | Unset):
     """

    id: UUID | Unset = UNSET
    cgrid: None | str | Unset = UNSET
    trunk: None | str | Unset = UNSET
    direction: None | Unset | VoiceRecordingDirectionType1 | VoiceRecordingDirectionType2Type1 | VoiceRecordingDirectionType3Type1 = UNSET
    trigger: None | str | Unset = UNSET
    caller_id_number: None | str | Unset = UNSET
    caller_id_name: None | str | Unset = UNSET
    duration_seconds: int | Unset = UNSET
    recorded_at: datetime.datetime | None | Unset = UNSET
    retention_expires_at: datetime.datetime | None | Unset = UNSET
    download_url: str | Unset = UNSET
    download_url_expires_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        cgrid: None | str | Unset
        if isinstance(self.cgrid, Unset):
            cgrid = UNSET
        else:
            cgrid = self.cgrid

        trunk: None | str | Unset
        if isinstance(self.trunk, Unset):
            trunk = UNSET
        else:
            trunk = self.trunk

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

        trigger: None | str | Unset
        if isinstance(self.trigger, Unset):
            trigger = UNSET
        else:
            trigger = self.trigger

        caller_id_number: None | str | Unset
        if isinstance(self.caller_id_number, Unset):
            caller_id_number = UNSET
        else:
            caller_id_number = self.caller_id_number

        caller_id_name: None | str | Unset
        if isinstance(self.caller_id_name, Unset):
            caller_id_name = UNSET
        else:
            caller_id_name = self.caller_id_name

        duration_seconds = self.duration_seconds

        recorded_at: None | str | Unset
        if isinstance(self.recorded_at, Unset):
            recorded_at = UNSET
        elif isinstance(self.recorded_at, datetime.datetime):
            recorded_at = self.recorded_at.isoformat()
        else:
            recorded_at = self.recorded_at

        retention_expires_at: None | str | Unset
        if isinstance(self.retention_expires_at, Unset):
            retention_expires_at = UNSET
        elif isinstance(self.retention_expires_at, datetime.datetime):
            retention_expires_at = self.retention_expires_at.isoformat()
        else:
            retention_expires_at = self.retention_expires_at

        download_url = self.download_url

        download_url_expires_at: str | Unset = UNSET
        if not isinstance(self.download_url_expires_at, Unset):
            download_url_expires_at = self.download_url_expires_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if cgrid is not UNSET:
            field_dict["cgrid"] = cgrid
        if trunk is not UNSET:
            field_dict["trunk"] = trunk
        if direction is not UNSET:
            field_dict["direction"] = direction
        if trigger is not UNSET:
            field_dict["trigger"] = trigger
        if caller_id_number is not UNSET:
            field_dict["callerIdNumber"] = caller_id_number
        if caller_id_name is not UNSET:
            field_dict["callerIdName"] = caller_id_name
        if duration_seconds is not UNSET:
            field_dict["durationSeconds"] = duration_seconds
        if recorded_at is not UNSET:
            field_dict["recordedAt"] = recorded_at
        if retention_expires_at is not UNSET:
            field_dict["retentionExpiresAt"] = retention_expires_at
        if download_url is not UNSET:
            field_dict["downloadUrl"] = download_url
        if download_url_expires_at is not UNSET:
            field_dict["downloadUrlExpiresAt"] = download_url_expires_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_cgrid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cgrid = _parse_cgrid(d.pop("cgrid", UNSET))


        def _parse_trunk(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trunk = _parse_trunk(d.pop("trunk", UNSET))


        def _parse_direction(data: object) -> None | Unset | VoiceRecordingDirectionType1 | VoiceRecordingDirectionType2Type1 | VoiceRecordingDirectionType3Type1:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                direction_type_1 = check_voice_recording_direction_type_1(data)



                return direction_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                direction_type_2_type_1 = check_voice_recording_direction_type_2_type_1(data)



                return direction_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                direction_type_3_type_1 = check_voice_recording_direction_type_3_type_1(data)



                return direction_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | VoiceRecordingDirectionType1 | VoiceRecordingDirectionType2Type1 | VoiceRecordingDirectionType3Type1, data)

        direction = _parse_direction(d.pop("direction", UNSET))


        def _parse_trigger(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trigger = _parse_trigger(d.pop("trigger", UNSET))


        def _parse_caller_id_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        caller_id_number = _parse_caller_id_number(d.pop("callerIdNumber", UNSET))


        def _parse_caller_id_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        caller_id_name = _parse_caller_id_name(d.pop("callerIdName", UNSET))


        duration_seconds = d.pop("durationSeconds", UNSET)

        def _parse_recorded_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                recorded_at_type_0 = datetime.datetime.fromisoformat(data)



                return recorded_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        recorded_at = _parse_recorded_at(d.pop("recordedAt", UNSET))


        def _parse_retention_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                retention_expires_at_type_0 = datetime.datetime.fromisoformat(data)



                return retention_expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        retention_expires_at = _parse_retention_expires_at(d.pop("retentionExpiresAt", UNSET))


        download_url = d.pop("downloadUrl", UNSET)

        _download_url_expires_at = d.pop("downloadUrlExpiresAt", UNSET)
        download_url_expires_at: datetime.datetime | Unset
        if isinstance(_download_url_expires_at,  Unset):
            download_url_expires_at = UNSET
        else:
            download_url_expires_at = datetime.datetime.fromisoformat(_download_url_expires_at)




        get_call_recording_response_200_result = cls(
            id=id,
            cgrid=cgrid,
            trunk=trunk,
            direction=direction,
            trigger=trigger,
            caller_id_number=caller_id_number,
            caller_id_name=caller_id_name,
            duration_seconds=duration_seconds,
            recorded_at=recorded_at,
            retention_expires_at=retention_expires_at,
            download_url=download_url,
            download_url_expires_at=download_url_expires_at,
        )


        get_call_recording_response_200_result.additional_properties = d
        return get_call_recording_response_200_result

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
