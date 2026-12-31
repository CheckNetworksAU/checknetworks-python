from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.start_voice_call_stream_body_codec import check_start_voice_call_stream_body_codec
from ..models.start_voice_call_stream_body_codec import StartVoiceCallStreamBodyCodec
from ..models.start_voice_call_stream_body_tracks import check_start_voice_call_stream_body_tracks
from ..models.start_voice_call_stream_body_tracks import StartVoiceCallStreamBodyTracks
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.start_voice_call_stream_body_parameters import StartVoiceCallStreamBodyParameters





T = TypeVar("T", bound="StartVoiceCallStreamBody")



@_attrs_define
class StartVoiceCallStreamBody:
    """ 
        Attributes:
            url (None | str | Unset): Where to stream. The application's `streamUrl` when you send none. With neither it is
                a `422`.
            codec (StartVoiceCallStreamBodyCodec | Unset): `PCMU` at 8 kHz or `L16` at 16 kHz. The application's
                `streamCodec` when you send none.
            tracks (StartVoiceCallStreamBodyTracks | Unset): Whose audio we send you. `inbound` is the other party,
                `outbound` is what they hear. The application's `streamTracks` when you send none.
            parameters (StartVoiceCallStreamBodyParameters | Unset): Your own names and values, handed back in the stream's
                `start` message. Up to 20, each a name of up to 64 characters and text of up to 512.
     """

    url: None | str | Unset = UNSET
    codec: StartVoiceCallStreamBodyCodec | Unset = UNSET
    tracks: StartVoiceCallStreamBodyTracks | Unset = UNSET
    parameters: StartVoiceCallStreamBodyParameters | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.start_voice_call_stream_body_parameters import StartVoiceCallStreamBodyParameters # noqa: PLC0415
        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

        codec: str | Unset = UNSET
        if not isinstance(self.codec, Unset):
            codec = self.codec


        tracks: str | Unset = UNSET
        if not isinstance(self.tracks, Unset):
            tracks = self.tracks


        parameters: dict[str, Any] | Unset = UNSET
        if not isinstance(self.parameters, Unset):
            parameters = self.parameters.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if url is not UNSET:
            field_dict["url"] = url
        if codec is not UNSET:
            field_dict["codec"] = codec
        if tracks is not UNSET:
            field_dict["tracks"] = tracks
        if parameters is not UNSET:
            field_dict["parameters"] = parameters

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.start_voice_call_stream_body_parameters import StartVoiceCallStreamBodyParameters # noqa: PLC0415
        d = dict(src_dict)
        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("url", UNSET))


        _codec = d.pop("codec", UNSET)
        codec: StartVoiceCallStreamBodyCodec | Unset
        if isinstance(_codec,  Unset):
            codec = UNSET
        else:
            codec = check_start_voice_call_stream_body_codec(_codec)




        _tracks = d.pop("tracks", UNSET)
        tracks: StartVoiceCallStreamBodyTracks | Unset
        if isinstance(_tracks,  Unset):
            tracks = UNSET
        else:
            tracks = check_start_voice_call_stream_body_tracks(_tracks)




        _parameters = d.pop("parameters", UNSET)
        parameters: StartVoiceCallStreamBodyParameters | Unset
        if isinstance(_parameters,  Unset):
            parameters = UNSET
        else:
            parameters = StartVoiceCallStreamBodyParameters.from_dict(_parameters)




        start_voice_call_stream_body = cls(
            url=url,
            codec=codec,
            tracks=tracks,
            parameters=parameters,
        )


        start_voice_call_stream_body.additional_properties = d
        return start_voice_call_stream_body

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
