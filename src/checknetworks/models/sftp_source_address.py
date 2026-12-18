from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.sftp_source_address_status import check_sftp_source_address_status
from ..models.sftp_source_address_status import SftpSourceAddressStatus
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="SftpSourceAddress")



@_attrs_define
class SftpSourceAddress:
    """ An address your SFTP logins may connect from. Our SFTP server takes connections only from the addresses on your
    list.

        Attributes:
            id (UUID): The address's id, as `DELETE /sftp/source-addresses/{addressId}` takes it. Example:
                0192f0c4-5b7e-7c1a-9d3e-2f6a8b4c1d20.
            ip_address (str): The address as you would type it: a single address without its `/32`, or a prefix with its
                length. Example: 203.0.113.10.
            cidr (str): The address in CIDR form. A single address is `/32`. Example: 203.0.113.10/32.
            description (None | str): Your label for the address. Example: Head office.
            status (SftpSourceAddressStatus): `pending` until our firewall's next apply carries the address, which is within
                15 minutes. `live` once it does. `blocked` when we took it off the list for misuse: repeated failed logins from
                it, or a login from it as another account's user. A blocked address stays on your list, off the firewall, until
                our staff unblock it, and cannot be removed until then. Contact support to ask.
            live_at (datetime.datetime | None): When our firewall's apply carried the address, in UTC. Null while it is
                pending or blocked.
            blocked_at (datetime.datetime | None): When we blocked the address, in UTC. Null unless `status` is `blocked`.
            blocked_reason (None | str): Why we blocked the address. Null unless `status` is `blocked`.
            applies_by (datetime.datetime | None): When our firewall's next apply runs, in UTC, for a `pending` address.
                Null otherwise.
            created_at (datetime.datetime | None): When the address was added, in UTC.
     """

    id: UUID
    ip_address: str
    cidr: str
    description: None | str
    status: SftpSourceAddressStatus
    live_at: datetime.datetime | None
    blocked_at: datetime.datetime | None
    blocked_reason: None | str
    applies_by: datetime.datetime | None
    created_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        ip_address = self.ip_address

        cidr = self.cidr

        description: None | str
        description = self.description

        status: str = self.status

        live_at: None | str
        if isinstance(self.live_at, datetime.datetime):
            live_at = self.live_at.isoformat()
        else:
            live_at = self.live_at

        blocked_at: None | str
        if isinstance(self.blocked_at, datetime.datetime):
            blocked_at = self.blocked_at.isoformat()
        else:
            blocked_at = self.blocked_at

        blocked_reason: None | str
        blocked_reason = self.blocked_reason

        applies_by: None | str
        if isinstance(self.applies_by, datetime.datetime):
            applies_by = self.applies_by.isoformat()
        else:
            applies_by = self.applies_by

        created_at: None | str
        if isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "ipAddress": ip_address,
            "cidr": cidr,
            "description": description,
            "status": status,
            "liveAt": live_at,
            "blockedAt": blocked_at,
            "blockedReason": blocked_reason,
            "appliesBy": applies_by,
            "createdAt": created_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        ip_address = d.pop("ipAddress")

        cidr = d.pop("cidr")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))


        status = check_sftp_source_address_status(d.pop("status"))




        def _parse_live_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                live_at_type_0 = datetime.datetime.fromisoformat(data)



                return live_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        live_at = _parse_live_at(d.pop("liveAt"))


        def _parse_blocked_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                blocked_at_type_0 = datetime.datetime.fromisoformat(data)



                return blocked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        blocked_at = _parse_blocked_at(d.pop("blockedAt"))


        def _parse_blocked_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        blocked_reason = _parse_blocked_reason(d.pop("blockedReason"))


        def _parse_applies_by(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                applies_by_type_0 = datetime.datetime.fromisoformat(data)



                return applies_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        applies_by = _parse_applies_by(d.pop("appliesBy"))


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


        sftp_source_address = cls(
            id=id,
            ip_address=ip_address,
            cidr=cidr,
            description=description,
            status=status,
            live_at=live_at,
            blocked_at=blocked_at,
            blocked_reason=blocked_reason,
            applies_by=applies_by,
            created_at=created_at,
        )


        sftp_source_address.additional_properties = d
        return sftp_source_address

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
