from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_voice_application_body_stream_codec import check_update_voice_application_body_stream_codec
from ..models.update_voice_application_body_stream_codec import UpdateVoiceApplicationBodyStreamCodec
from ..models.update_voice_application_body_stream_tracks import check_update_voice_application_body_stream_tracks
from ..models.update_voice_application_body_stream_tracks import UpdateVoiceApplicationBodyStreamTracks
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.metadata import Metadata





T = TypeVar("T", bound="UpdateVoiceApplicationBody")



@_attrs_define
class UpdateVoiceApplicationBody:
    """ 
        Attributes:
            name (str | Unset): The application's name.
            event_url (str | Unset): The HTTPS address to send its calls' events to.
            stream_url (None | str | Unset): The WebSocket address a stream goes to when the command names none. Null clears
                it.
            stream_codec (UpdateVoiceApplicationBodyStreamCodec | Unset): The audio a stream carries.
            stream_tracks (UpdateVoiceApplicationBodyStreamTracks | Unset): Whose audio a stream sends you.
            international_calls (bool | Unset): Let its transfers and the calls it starts go overseas. An account we have
                barred from international calls answers `422`.
            external_ref (None | str | Unset): Your own reference for this object, such as your customer or job id. It saves
                you keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on
                your account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a
                trunk and a VPN user. Trunks, residential lines, Teams Direct Routing services and Voice API applications count
                as one kind, so a trunk and a line cannot share one either. A port in takes one too, kept for the port. The
                list's `externalRef` filter matches it exactly. Set it on create or with PATCH, on create only for a port in, or
                on an SMS sender request when you ask for the sender. Send null to clear it. Null when none is set. Example:
                CUST-1042.
            metadata (Metadata | None | Unset): Your own key-value pairs, as `Metadata` describes them. The map you send
                replaces the one we hold. `{}` or null clears it.
     """

    name: str | Unset = UNSET
    event_url: str | Unset = UNSET
    stream_url: None | str | Unset = UNSET
    stream_codec: UpdateVoiceApplicationBodyStreamCodec | Unset = UNSET
    stream_tracks: UpdateVoiceApplicationBodyStreamTracks | Unset = UNSET
    international_calls: bool | Unset = UNSET
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        name = self.name

        event_url = self.event_url

        stream_url: None | str | Unset
        if isinstance(self.stream_url, Unset):
            stream_url = UNSET
        else:
            stream_url = self.stream_url

        stream_codec: str | Unset = UNSET
        if not isinstance(self.stream_codec, Unset):
            stream_codec = self.stream_codec


        stream_tracks: str | Unset = UNSET
        if not isinstance(self.stream_tracks, Unset):
            stream_tracks = self.stream_tracks


        international_calls = self.international_calls

        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, Metadata):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if event_url is not UNSET:
            field_dict["eventUrl"] = event_url
        if stream_url is not UNSET:
            field_dict["streamUrl"] = stream_url
        if stream_codec is not UNSET:
            field_dict["streamCodec"] = stream_codec
        if stream_tracks is not UNSET:
            field_dict["streamTracks"] = stream_tracks
        if international_calls is not UNSET:
            field_dict["internationalCalls"] = international_calls
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        event_url = d.pop("eventUrl", UNSET)

        def _parse_stream_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stream_url = _parse_stream_url(d.pop("streamUrl", UNSET))


        _stream_codec = d.pop("streamCodec", UNSET)
        stream_codec: UpdateVoiceApplicationBodyStreamCodec | Unset
        if isinstance(_stream_codec,  Unset):
            stream_codec = UNSET
        else:
            stream_codec = check_update_voice_application_body_stream_codec(_stream_codec)




        _stream_tracks = d.pop("streamTracks", UNSET)
        stream_tracks: UpdateVoiceApplicationBodyStreamTracks | Unset
        if isinstance(_stream_tracks,  Unset):
            stream_tracks = UNSET
        else:
            stream_tracks = check_update_voice_application_body_stream_tracks(_stream_tracks)




        international_calls = d.pop("internationalCalls", UNSET)

        def _parse_external_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_ref = _parse_external_ref(d.pop("externalRef", UNSET))


        def _parse_metadata(data: object) -> Metadata | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_metadata_input_type_0 = Metadata.from_dict(data)



                return componentsschemas_metadata_input_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Metadata | None | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))


        update_voice_application_body = cls(
            name=name,
            event_url=event_url,
            stream_url=stream_url,
            stream_codec=stream_codec,
            stream_tracks=stream_tracks,
            international_calls=international_calls,
            external_ref=external_ref,
            metadata=metadata,
        )


        update_voice_application_body.additional_properties = d
        return update_voice_application_body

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
