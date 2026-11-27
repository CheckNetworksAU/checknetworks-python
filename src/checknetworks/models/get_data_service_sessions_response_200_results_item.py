from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="GetDataServiceSessionsResponse200ResultsItem")



@_attrs_define
class GetDataServiceSessionsResponse200ResultsItem:
    """ 
        Attributes:
            started_at (datetime.datetime | None):
            ended_at (datetime.datetime | None): Null while the session is open.
            duration_seconds (int | None):
            ipv4 (None | str):  Example: 100.64.1.9.
            download_bytes (int | None): Bytes sent to your customer.
            upload_bytes (int | None): Bytes your customer sent.
            mac (None | str): The router's MAC address, as the network reported it. Example: AA:BB:CC:DD:EE:FF.
            terminate_cause (None | str): Why the session ended, as RADIUS reports it (`Lost-Carrier`, `User-Request`…).
                Null while open. Example: Lost-Carrier.
     """

    started_at: datetime.datetime | None
    ended_at: datetime.datetime | None
    duration_seconds: int | None
    ipv4: None | str
    download_bytes: int | None
    upload_bytes: int | None
    mac: None | str
    terminate_cause: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        started_at: None | str
        if isinstance(self.started_at, datetime.datetime):
            started_at = self.started_at.isoformat()
        else:
            started_at = self.started_at

        ended_at: None | str
        if isinstance(self.ended_at, datetime.datetime):
            ended_at = self.ended_at.isoformat()
        else:
            ended_at = self.ended_at

        duration_seconds: int | None
        duration_seconds = self.duration_seconds

        ipv4: None | str
        ipv4 = self.ipv4

        download_bytes: int | None
        download_bytes = self.download_bytes

        upload_bytes: int | None
        upload_bytes = self.upload_bytes

        mac: None | str
        mac = self.mac

        terminate_cause: None | str
        terminate_cause = self.terminate_cause


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "startedAt": started_at,
            "endedAt": ended_at,
            "durationSeconds": duration_seconds,
            "ipv4": ipv4,
            "downloadBytes": download_bytes,
            "uploadBytes": upload_bytes,
            "mac": mac,
            "terminateCause": terminate_cause,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_started_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_at_type_0 = datetime.datetime.fromisoformat(data)



                return started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        started_at = _parse_started_at(d.pop("startedAt"))


        def _parse_ended_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ended_at_type_0 = datetime.datetime.fromisoformat(data)



                return ended_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        ended_at = _parse_ended_at(d.pop("endedAt"))


        def _parse_duration_seconds(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        duration_seconds = _parse_duration_seconds(d.pop("durationSeconds"))


        def _parse_ipv4(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ipv4 = _parse_ipv4(d.pop("ipv4"))


        def _parse_download_bytes(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        download_bytes = _parse_download_bytes(d.pop("downloadBytes"))


        def _parse_upload_bytes(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        upload_bytes = _parse_upload_bytes(d.pop("uploadBytes"))


        def _parse_mac(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        mac = _parse_mac(d.pop("mac"))


        def _parse_terminate_cause(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        terminate_cause = _parse_terminate_cause(d.pop("terminateCause"))


        get_data_service_sessions_response_200_results_item = cls(
            started_at=started_at,
            ended_at=ended_at,
            duration_seconds=duration_seconds,
            ipv4=ipv4,
            download_bytes=download_bytes,
            upload_bytes=upload_bytes,
            mac=mac,
            terminate_cause=terminate_cause,
        )


        get_data_service_sessions_response_200_results_item.additional_properties = d
        return get_data_service_sessions_response_200_results_item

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
