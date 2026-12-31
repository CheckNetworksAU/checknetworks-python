from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.voice_application_status import check_voice_application_status
from ..models.voice_application_status import VoiceApplicationStatus
from ..models.voice_application_stream_codec import check_voice_application_stream_codec
from ..models.voice_application_stream_codec import VoiceApplicationStreamCodec
from ..models.voice_application_stream_tracks import check_voice_application_stream_tracks
from ..models.voice_application_stream_tracks import VoiceApplicationStreamTracks
from ..models.voice_application_suspended_by_type_1 import check_voice_application_suspended_by_type_1
from ..models.voice_application_suspended_by_type_1 import VoiceApplicationSuspendedByType1
from ..models.voice_application_suspended_by_type_2_type_1 import check_voice_application_suspended_by_type_2_type_1
from ..models.voice_application_suspended_by_type_2_type_1 import VoiceApplicationSuspendedByType2Type1
from ..models.voice_application_suspended_by_type_3_type_1 import check_voice_application_suspended_by_type_3_type_1
from ..models.voice_application_suspended_by_type_3_type_1 import VoiceApplicationSuspendedByType3Type1
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata





T = TypeVar("T", bound="VoiceApplication")



@_attrs_define
class VoiceApplication:
    """ A Voice API application: where we send the events of the calls it holds, and its settings. Numbers route to it by
    its `id`. Its signing secret is shown only when you create the application or rotate the secret.

        Attributes:
            id (UUID): The application's id. A number's `application` route takes it as `routeTarget`, and each event names
                it as `applicationId`. Example: 6b1f3c52-8d0e-4a57-9f0b-2c4de17a90b3.
            name (str):  Example: Front desk agent.
            external_ref (None | str): Your own reference for this object, such as your customer or job id. It saves you
                keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on your
                account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a trunk
                and a VPN user. Trunks, residential lines, Teams Direct Routing services and Voice API applications count as one
                kind, so a trunk and a line cannot share one either. A port in takes one too, kept for the port. The list's
                `externalRef` filter matches it exactly. Set it on create or with PATCH, on create only for a port in, or on an
                SMS sender request when you ask for the sender. Send null to clear it. Null when none is set. Example:
                CUST-1042.
            metadata (Metadata): Your own key-value pairs on this object. You can set at most 20 keys. Each key can be up to
                40 letters, digits, `_`, `.` or `-`. Each value is text of up to 255 characters. We store them and send them
                back on reads and webhooks. We never act on them. A map you send replaces the one we hold. Send `{}` or null to
                clear it. An empty object when none is set. Example: {'costCentre': 'BNE-04', 'salesRep': 'jlee'}.
            status (VoiceApplicationStatus): A `suspended` application takes no new calls. They go to the number's next
                route.
            suspended_by (None | VoiceApplicationSuspendedByType1 | VoiceApplicationSuspendedByType2Type1 |
                VoiceApplicationSuspendedByType3Type1): Who suspended it. Null unless `status` is `suspended`.
            end_user (None | str): The end user it is for, by its public number. Null for your own. Example: 100042.
            event_url (str): The HTTPS address we send its calls' events to. Example: https://calls.example.com/events.
            stream_url (None | str): The WebSocket address a stream goes to when the command names none. Example:
                wss://calls.example.com/stream.
            stream_codec (VoiceApplicationStreamCodec): The audio a stream carries unless the command says otherwise. `PCMU`
                is 8 kHz, `L16` is 16 kHz.
            stream_tracks (VoiceApplicationStreamTracks): Whose audio a stream sends you unless the command says otherwise.
                `inbound` is the other party, `outbound` is what they hear.
            international_calls (bool): Whether its transfers and the calls it starts may go overseas. Your account's
                international limits and holds still apply.
            max_calls (int): How many calls it may hold at once. Check Networks sets it. Contact support to change it.
                Example: 20.
            previous_secret_expires_at (datetime.datetime | None): After a rotation, when the last signing secret stops
                signing. Null when only one secret signs.
            created_at (datetime.datetime | None):
            brand (None | Unset | UUID): The brand it belongs to, by its id from `GET /brands`. Null when it belongs to no
                brand. Example: 0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10.
     """

    id: UUID
    name: str
    external_ref: None | str
    metadata: Metadata
    status: VoiceApplicationStatus
    suspended_by: None | VoiceApplicationSuspendedByType1 | VoiceApplicationSuspendedByType2Type1 | VoiceApplicationSuspendedByType3Type1
    end_user: None | str
    event_url: str
    stream_url: None | str
    stream_codec: VoiceApplicationStreamCodec
    stream_tracks: VoiceApplicationStreamTracks
    international_calls: bool
    max_calls: int
    previous_secret_expires_at: datetime.datetime | None
    created_at: datetime.datetime | None
    brand: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        id = str(self.id)

        name = self.name

        external_ref: None | str
        external_ref = self.external_ref

        metadata = self.metadata.to_dict()

        status: str = self.status

        suspended_by: None | str
        if isinstance(self.suspended_by, str):
            suspended_by = self.suspended_by
        elif isinstance(self.suspended_by, str):
            suspended_by = self.suspended_by
        elif isinstance(self.suspended_by, str):
            suspended_by = self.suspended_by
        else:
            suspended_by = self.suspended_by

        end_user: None | str
        end_user = self.end_user

        event_url = self.event_url

        stream_url: None | str
        stream_url = self.stream_url

        stream_codec: str = self.stream_codec

        stream_tracks: str = self.stream_tracks

        international_calls = self.international_calls

        max_calls = self.max_calls

        previous_secret_expires_at: None | str
        if isinstance(self.previous_secret_expires_at, datetime.datetime):
            previous_secret_expires_at = self.previous_secret_expires_at.isoformat()
        else:
            previous_secret_expires_at = self.previous_secret_expires_at

        created_at: None | str
        if isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        brand: None | str | Unset
        if isinstance(self.brand, Unset):
            brand = UNSET
        elif isinstance(self.brand, UUID):
            brand = str(self.brand)
        else:
            brand = self.brand


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
            "externalRef": external_ref,
            "metadata": metadata,
            "status": status,
            "suspendedBy": suspended_by,
            "endUser": end_user,
            "eventUrl": event_url,
            "streamUrl": stream_url,
            "streamCodec": stream_codec,
            "streamTracks": stream_tracks,
            "internationalCalls": international_calls,
            "maxCalls": max_calls,
            "previousSecretExpiresAt": previous_secret_expires_at,
            "createdAt": created_at,
        })
        if brand is not UNSET:
            field_dict["brand"] = brand

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        name = d.pop("name")

        def _parse_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_ref = _parse_external_ref(d.pop("externalRef"))


        metadata = Metadata.from_dict(d.pop("metadata"))




        status = check_voice_application_status(d.pop("status"))




        def _parse_suspended_by(data: object) -> None | VoiceApplicationSuspendedByType1 | VoiceApplicationSuspendedByType2Type1 | VoiceApplicationSuspendedByType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                suspended_by_type_1 = check_voice_application_suspended_by_type_1(data)



                return suspended_by_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                suspended_by_type_2_type_1 = check_voice_application_suspended_by_type_2_type_1(data)



                return suspended_by_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                suspended_by_type_3_type_1 = check_voice_application_suspended_by_type_3_type_1(data)



                return suspended_by_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | VoiceApplicationSuspendedByType1 | VoiceApplicationSuspendedByType2Type1 | VoiceApplicationSuspendedByType3Type1, data)

        suspended_by = _parse_suspended_by(d.pop("suspendedBy"))


        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        event_url = d.pop("eventUrl")

        def _parse_stream_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        stream_url = _parse_stream_url(d.pop("streamUrl"))


        stream_codec = check_voice_application_stream_codec(d.pop("streamCodec"))




        stream_tracks = check_voice_application_stream_tracks(d.pop("streamTracks"))




        international_calls = d.pop("internationalCalls")

        max_calls = d.pop("maxCalls")

        def _parse_previous_secret_expires_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_secret_expires_at_type_0 = datetime.datetime.fromisoformat(data)



                return previous_secret_expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        previous_secret_expires_at = _parse_previous_secret_expires_at(d.pop("previousSecretExpiresAt"))


        def _parse_created_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        created_at = _parse_created_at(d.pop("createdAt"))


        def _parse_brand(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_brand_id_type_0 = UUID(data)



                return componentsschemas_brand_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        brand = _parse_brand(d.pop("brand", UNSET))


        voice_application = cls(
            id=id,
            name=name,
            external_ref=external_ref,
            metadata=metadata,
            status=status,
            suspended_by=suspended_by,
            end_user=end_user,
            event_url=event_url,
            stream_url=stream_url,
            stream_codec=stream_codec,
            stream_tracks=stream_tracks,
            international_calls=international_calls,
            max_calls=max_calls,
            previous_secret_expires_at=previous_secret_expires_at,
            created_at=created_at,
            brand=brand,
        )


        voice_application.additional_properties = d
        return voice_application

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
