from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.private_network_site_path_state import check_private_network_site_path_state
from ..models.private_network_site_path_state import PrivateNetworkSitePathState
from ..models.private_network_site_state import check_private_network_site_state
from ..models.private_network_site_state import PrivateNetworkSiteState
from ..models.private_network_site_type import check_private_network_site_type
from ..models.private_network_site_type import PrivateNetworkSiteType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.private_network_site_addressing import PrivateNetworkSiteAddressing
  from ..models.private_network_site_port_type_0 import PrivateNetworkSitePortType0
  from ..models.private_network_site_service_type_0 import PrivateNetworkSiteServiceType0





T = TypeVar("T", bound="PrivateNetworkSite")



@_attrs_define
class PrivateNetworkSite:
    """ One site of a private network: one of your data services delivered at layer 2, or a tag on one of your
    interconnects.

        Attributes:
            id (UUID): The site's id. Example: 8d2f4a6c-1e3b-4c5d-9f7a-0b2c4d6e8f1a.
            type_ (PrivateNetworkSiteType): A data service (`service`) or a tag on one of your interconnects (`port`).
            location (str): The network site the site is at (`qld`, `nsw`), as an interconnect names its own. Example: qld.
            state (PrivateNetworkSiteState): `active` passes traffic; `cut` keeps its place and passes nothing until you
                restore it; `removed` has left the network.
            path_state (PrivateNetworkSitePathState): Where our network has the site: `pending` until it is applied, usually
                within a few minutes of a change, then what was last applied. `failed` says why in `pathError`; we are told and
                act on it.
            slot (int): The site's place in the network, from 1.
            service (None | PrivateNetworkSiteServiceType0 | Unset): The data service, for a `service` site.
            port (None | PrivateNetworkSitePortType0 | Unset): The interconnect and tag, for a `port` site.
            path_error (None | str | Unset): Why the site could not be applied, when `pathState` is `failed`.
            addressing (PrivateNetworkSiteAddressing | Unset): How a routed network's site is addressed. Every address is
                private IPv4 (10.0.0.0/8, 172.16.0.0/12 or 192.168.0.0/16). No site of a network may overlap another, by its
                subnet or a route; another customer's network may use the same ranges.
            backup_of (UUID | Unset): A backup service only: the `id` of the site it backs up. Absent on every other site.
            check_address (str | Unset): A backup service only: the address of your device at the site that our network asks
                through both services to choose which carries the site. Example: 192.168.1.1.
            backup_site_id (UUID | Unset): A site with a backup service only: the backup's `id`. Absent on every other site.
            added_at (datetime.datetime | None | Unset):
            removed_at (datetime.datetime | None | Unset):
     """

    id: UUID
    type_: PrivateNetworkSiteType
    location: str
    state: PrivateNetworkSiteState
    path_state: PrivateNetworkSitePathState
    slot: int
    service: None | PrivateNetworkSiteServiceType0 | Unset = UNSET
    port: None | PrivateNetworkSitePortType0 | Unset = UNSET
    path_error: None | str | Unset = UNSET
    addressing: PrivateNetworkSiteAddressing | Unset = UNSET
    backup_of: UUID | Unset = UNSET
    check_address: str | Unset = UNSET
    backup_site_id: UUID | Unset = UNSET
    added_at: datetime.datetime | None | Unset = UNSET
    removed_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.private_network_site_addressing import PrivateNetworkSiteAddressing # noqa: PLC0415
        from ..models.private_network_site_port_type_0 import PrivateNetworkSitePortType0 # noqa: PLC0415
        from ..models.private_network_site_service_type_0 import PrivateNetworkSiteServiceType0 # noqa: PLC0415
        id = str(self.id)

        type_: str = self.type_

        location = self.location

        state: str = self.state

        path_state: str = self.path_state

        slot = self.slot

        service: dict[str, Any] | None | Unset
        if isinstance(self.service, Unset):
            service = UNSET
        elif isinstance(self.service, PrivateNetworkSiteServiceType0):
            service = self.service.to_dict()
        else:
            service = self.service

        port: dict[str, Any] | None | Unset
        if isinstance(self.port, Unset):
            port = UNSET
        elif isinstance(self.port, PrivateNetworkSitePortType0):
            port = self.port.to_dict()
        else:
            port = self.port

        path_error: None | str | Unset
        if isinstance(self.path_error, Unset):
            path_error = UNSET
        else:
            path_error = self.path_error

        addressing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.addressing, Unset):
            addressing = self.addressing.to_dict()

        backup_of: str | Unset = UNSET
        if not isinstance(self.backup_of, Unset):
            backup_of = str(self.backup_of)

        check_address = self.check_address

        backup_site_id: str | Unset = UNSET
        if not isinstance(self.backup_site_id, Unset):
            backup_site_id = str(self.backup_site_id)

        added_at: None | str | Unset
        if isinstance(self.added_at, Unset):
            added_at = UNSET
        elif isinstance(self.added_at, datetime.datetime):
            added_at = self.added_at.isoformat()
        else:
            added_at = self.added_at

        removed_at: None | str | Unset
        if isinstance(self.removed_at, Unset):
            removed_at = UNSET
        elif isinstance(self.removed_at, datetime.datetime):
            removed_at = self.removed_at.isoformat()
        else:
            removed_at = self.removed_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "type": type_,
            "location": location,
            "state": state,
            "pathState": path_state,
            "slot": slot,
        })
        if service is not UNSET:
            field_dict["service"] = service
        if port is not UNSET:
            field_dict["port"] = port
        if path_error is not UNSET:
            field_dict["pathError"] = path_error
        if addressing is not UNSET:
            field_dict["addressing"] = addressing
        if backup_of is not UNSET:
            field_dict["backupOf"] = backup_of
        if check_address is not UNSET:
            field_dict["checkAddress"] = check_address
        if backup_site_id is not UNSET:
            field_dict["backupSiteId"] = backup_site_id
        if added_at is not UNSET:
            field_dict["addedAt"] = added_at
        if removed_at is not UNSET:
            field_dict["removedAt"] = removed_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.private_network_site_addressing import PrivateNetworkSiteAddressing # noqa: PLC0415
        from ..models.private_network_site_port_type_0 import PrivateNetworkSitePortType0 # noqa: PLC0415
        from ..models.private_network_site_service_type_0 import PrivateNetworkSiteServiceType0 # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        type_ = check_private_network_site_type(d.pop("type"))




        location = d.pop("location")

        state = check_private_network_site_state(d.pop("state"))




        path_state = check_private_network_site_path_state(d.pop("pathState"))




        slot = d.pop("slot")

        def _parse_service(data: object) -> None | PrivateNetworkSiteServiceType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                service_type_0 = PrivateNetworkSiteServiceType0.from_dict(data)



                return service_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PrivateNetworkSiteServiceType0 | Unset, data)

        service = _parse_service(d.pop("service", UNSET))


        def _parse_port(data: object) -> None | PrivateNetworkSitePortType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                port_type_0 = PrivateNetworkSitePortType0.from_dict(data)



                return port_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PrivateNetworkSitePortType0 | Unset, data)

        port = _parse_port(d.pop("port", UNSET))


        def _parse_path_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        path_error = _parse_path_error(d.pop("pathError", UNSET))


        _addressing = d.pop("addressing", UNSET)
        addressing: PrivateNetworkSiteAddressing | Unset
        if isinstance(_addressing,  Unset):
            addressing = UNSET
        else:
            addressing = PrivateNetworkSiteAddressing.from_dict(_addressing)




        _backup_of = d.pop("backupOf", UNSET)
        backup_of: UUID | Unset
        if isinstance(_backup_of,  Unset):
            backup_of = UNSET
        else:
            backup_of = UUID(_backup_of)




        check_address = d.pop("checkAddress", UNSET)

        _backup_site_id = d.pop("backupSiteId", UNSET)
        backup_site_id: UUID | Unset
        if isinstance(_backup_site_id,  Unset):
            backup_site_id = UNSET
        else:
            backup_site_id = UUID(_backup_site_id)




        def _parse_added_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                added_at_type_0 = datetime.datetime.fromisoformat(data)



                return added_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        added_at = _parse_added_at(d.pop("addedAt", UNSET))


        def _parse_removed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                removed_at_type_0 = datetime.datetime.fromisoformat(data)



                return removed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        removed_at = _parse_removed_at(d.pop("removedAt", UNSET))


        private_network_site = cls(
            id=id,
            type_=type_,
            location=location,
            state=state,
            path_state=path_state,
            slot=slot,
            service=service,
            port=port,
            path_error=path_error,
            addressing=addressing,
            backup_of=backup_of,
            check_address=check_address,
            backup_site_id=backup_site_id,
            added_at=added_at,
            removed_at=removed_at,
        )


        private_network_site.additional_properties = d
        return private_network_site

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
