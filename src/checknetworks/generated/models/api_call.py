from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="ApiCall")



@_attrs_define
class ApiCall:
    """ One call one of your API keys made: a summary, kept for 30 days. It never
    holds the request or response body, the query string or any header.

        Attributes:
            id (str): The call's `CN-Message-Id`. Quote it to Support to find the call. Example: 01JD4Z8X7K3M2N5P6Q7R8S9T0V.
            key_id (None | str): The key that made it, its `client_id`.
            key_name (None | str): The key's name as it is now; `null` once the key is gone.
            method (str):  Example: GET.
            route (None | str): The endpoint, as a pattern (`/v2/tickets/{ticketRef}`), so calls to the same endpoint group
                together. `null` for a path no endpoint matched. Example: /v2/tickets/{ticketRef}.
            path (str): The path called, without the query string. Example: /v2/tickets/TKT-10234.
            status (int): The HTTP status we answered. Example: 200.
            duration_ms (int): How long we took to answer, in milliseconds.
            ip (None | str): The address the call came from. Example: 203.0.113.9.
            created_at (datetime.datetime): When the call was made, in UTC.
     """

    id: str
    key_id: None | str
    key_name: None | str
    method: str
    route: None | str
    path: str
    status: int
    duration_ms: int
    ip: None | str
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        key_id: None | str
        key_id = self.key_id

        key_name: None | str
        key_name = self.key_name

        method = self.method

        route: None | str
        route = self.route

        path = self.path

        status = self.status

        duration_ms = self.duration_ms

        ip: None | str
        ip = self.ip

        created_at = self.created_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "keyId": key_id,
            "keyName": key_name,
            "method": method,
            "route": route,
            "path": path,
            "status": status,
            "durationMs": duration_ms,
            "ip": ip,
            "createdAt": created_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        def _parse_key_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        key_id = _parse_key_id(d.pop("keyId"))


        def _parse_key_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        key_name = _parse_key_name(d.pop("keyName"))


        method = d.pop("method")

        def _parse_route(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        route = _parse_route(d.pop("route"))


        path = d.pop("path")

        status = d.pop("status")

        duration_ms = d.pop("durationMs")

        def _parse_ip(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ip = _parse_ip(d.pop("ip"))


        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        api_call = cls(
            id=id,
            key_id=key_id,
            key_name=key_name,
            method=method,
            route=route,
            path=path,
            status=status,
            duration_ms=duration_ms,
            ip=ip,
            created_at=created_at,
        )


        api_call.additional_properties = d
        return api_call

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
