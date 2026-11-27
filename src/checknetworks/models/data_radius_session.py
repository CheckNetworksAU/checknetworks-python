from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_radius_session_source import check_data_radius_session_source
from ..models.data_radius_session_source import DataRadiusSessionSource
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="DataRadiusSession")



@_attrs_define
class DataRadiusSession:
    """ A live RADIUS session. Traffic is named from the end user's point of view. What they sent is the upload.

        Attributes:
            id (str | Unset): The RADIUS user reference this session belongs to. Example: USR123456789011.
            username (str | Unset): The username the session authenticated with. Example: smith-family@example.net.au.
            source (DataRadiusSessionSource | Unset): Where we read the session from. `checknetworks` is our own RADIUS. For
                some services it is read live on this request. `opticomm` is Opticomm's session history from the latest session
                check, as at `lastSeenAt`.
            started_at (datetime.datetime | None | Unset): When the session came up. Null if the carrier does not give it.
            last_seen_at (datetime.datetime | Unset): When we last heard accounting for the session. For a session read live
                this is the time of the read. For an `opticomm` session it is when Opticomm reported the session.
            duration_seconds (int | None | Unset): How long the session has been up. For a session read live we count it
                from `startedAt`, and it is null when `startedAt` is. For an `opticomm` session it is as Opticomm reported it.
                Example: 86400.
            ip_address (None | str | Unset): The address assigned to the session. Example: 100.64.12.19.
            upload_bytes (int | None | Unset): Traffic sent by the end user. For a session read live, traffic is reported to
                two decimal places of a unit, such as 27.38 GB, and this is that amount in bytes, with GB taken as 10^9. Null if
                there is no figure.
            download_bytes (int | None | Unset): Traffic sent to the end user, converted the same way as `uploadBytes`.
     """

    id: str | Unset = UNSET
    username: str | Unset = UNSET
    source: DataRadiusSessionSource | Unset = UNSET
    started_at: datetime.datetime | None | Unset = UNSET
    last_seen_at: datetime.datetime | Unset = UNSET
    duration_seconds: int | None | Unset = UNSET
    ip_address: None | str | Unset = UNSET
    upload_bytes: int | None | Unset = UNSET
    download_bytes: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        username = self.username

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source


        started_at: None | str | Unset
        if isinstance(self.started_at, Unset):
            started_at = UNSET
        elif isinstance(self.started_at, datetime.datetime):
            started_at = self.started_at.isoformat()
        else:
            started_at = self.started_at

        last_seen_at: str | Unset = UNSET
        if not isinstance(self.last_seen_at, Unset):
            last_seen_at = self.last_seen_at.isoformat()

        duration_seconds: int | None | Unset
        if isinstance(self.duration_seconds, Unset):
            duration_seconds = UNSET
        else:
            duration_seconds = self.duration_seconds

        ip_address: None | str | Unset
        if isinstance(self.ip_address, Unset):
            ip_address = UNSET
        else:
            ip_address = self.ip_address

        upload_bytes: int | None | Unset
        if isinstance(self.upload_bytes, Unset):
            upload_bytes = UNSET
        else:
            upload_bytes = self.upload_bytes

        download_bytes: int | None | Unset
        if isinstance(self.download_bytes, Unset):
            download_bytes = UNSET
        else:
            download_bytes = self.download_bytes


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if username is not UNSET:
            field_dict["username"] = username
        if source is not UNSET:
            field_dict["source"] = source
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if last_seen_at is not UNSET:
            field_dict["lastSeenAt"] = last_seen_at
        if duration_seconds is not UNSET:
            field_dict["durationSeconds"] = duration_seconds
        if ip_address is not UNSET:
            field_dict["ipAddress"] = ip_address
        if upload_bytes is not UNSET:
            field_dict["uploadBytes"] = upload_bytes
        if download_bytes is not UNSET:
            field_dict["downloadBytes"] = download_bytes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        username = d.pop("username", UNSET)

        _source = d.pop("source", UNSET)
        source: DataRadiusSessionSource | Unset
        if isinstance(_source,  Unset):
            source = UNSET
        else:
            source = check_data_radius_session_source(_source)




        def _parse_started_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_at_type_0 = datetime.datetime.fromisoformat(data)



                return started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        started_at = _parse_started_at(d.pop("startedAt", UNSET))


        _last_seen_at = d.pop("lastSeenAt", UNSET)
        last_seen_at: datetime.datetime | Unset
        if isinstance(_last_seen_at,  Unset):
            last_seen_at = UNSET
        else:
            last_seen_at = datetime.datetime.fromisoformat(_last_seen_at)




        def _parse_duration_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        duration_seconds = _parse_duration_seconds(d.pop("durationSeconds", UNSET))


        def _parse_ip_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ip_address = _parse_ip_address(d.pop("ipAddress", UNSET))


        def _parse_upload_bytes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        upload_bytes = _parse_upload_bytes(d.pop("uploadBytes", UNSET))


        def _parse_download_bytes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        download_bytes = _parse_download_bytes(d.pop("downloadBytes", UNSET))


        data_radius_session = cls(
            id=id,
            username=username,
            source=source,
            started_at=started_at,
            last_seen_at=last_seen_at,
            duration_seconds=duration_seconds,
            ip_address=ip_address,
            upload_bytes=upload_bytes,
            download_bytes=download_bytes,
        )


        data_radius_session.additional_properties = d
        return data_radius_session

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
