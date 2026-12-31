from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.private_network_kind import check_private_network_kind
from ..models.private_network_kind import PrivateNetworkKind
from ..models.private_network_state import check_private_network_state
from ..models.private_network_state import PrivateNetworkState
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata
  from ..models.private_network_site import PrivateNetworkSite





T = TypeVar("T", bound="PrivateNetwork")



@_attrs_define
class PrivateNetwork:
    """ A two-site link or a many-site network: your sites joined at layer 2 in their own network, apart from the internet
    and from your other networks.

        Attributes:
            id (UUID): The network's id. Example: 3c9e1f7a-2b4d-4e6f-8a1c-5d7e9f0a2b3c.
            name (str):  Example: Head office and branches.
            kind (PrivateNetworkKind): A two-site link holds exactly two sites; a many-site network up to `maxSites`. A
                routed network (not available yet) holds up to `maxSites`, each in its own private subnet, routed between them,
                with an optional internet breakout.
            state (PrivateNetworkState):
            max_sites (int): The most sites the network may hold. Example: 50.
            href (str | Unset): This network's own URL.
            brand (None | Unset | UUID): The brand it belongs to, by its id from `GET /brands`. Null when it belongs to no
                brand. Example: 0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10.
            end_user (None | str | Unset): The end user's number when the network is an end user's: it then takes only that
                end user's services, and the end user sees it. Null for your own. Example: 100042.
            external_ref (None | str | Unset): Your own reference for this object, such as your customer or job id. It saves
                you keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on
                your account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a
                trunk and a VPN user. Trunks, residential lines, Teams Direct Routing services and Voice API applications count
                as one kind, so a trunk and a line cannot share one either. A port in takes one too, kept for the port. The
                list's `externalRef` filter matches it exactly. Set it on create or with PATCH, on create only for a port in, or
                on an SMS sender request when you ask for the sender. Send null to clear it. Null when none is set. Example:
                CUST-1042.
            metadata (Metadata | Unset): Your own key-value pairs on this object. You can set at most 20 keys. Each key can
                be up to 40 letters, digits, `_`, `.` or `-`. Each value is text of up to 255 characters. We store them and send
                them back on reads and webhooks. We never act on them. A map you send replaces the one we hold. Send `{}` or
                null to clear it. An empty object when none is set. Example: {'costCentre': 'BNE-04', 'salesRep': 'jlee'}.
            breakout (bool | Unset): A routed network only (not available yet): whether its sites reach the internet. Off by
                default. Absent on the other kinds.
            breakout_ip (None | str | Unset): A routed network only (not available yet): the one public IPv4 address every
                site's internet traffic leaves from while the breakout is on, whichever state the site is in; null while it is
                off. Switching the breakout off and on again may give another address. Absent on the other kinds. Example:
                203.0.113.1.
            created_at (datetime.datetime | None | Unset):
            removed_at (datetime.datetime | None | Unset):
            sites (list[PrivateNetworkSite] | Unset): The sites in the network, by slot. A removed site is not listed.
     """

    id: UUID
    name: str
    kind: PrivateNetworkKind
    state: PrivateNetworkState
    max_sites: int
    href: str | Unset = UNSET
    brand: None | Unset | UUID = UNSET
    end_user: None | str | Unset = UNSET
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | Unset = UNSET
    breakout: bool | Unset = UNSET
    breakout_ip: None | str | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    removed_at: datetime.datetime | None | Unset = UNSET
    sites: list[PrivateNetworkSite] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.private_network_site import PrivateNetworkSite # noqa: PLC0415
        id = str(self.id)

        name = self.name

        kind: str = self.kind

        state: str = self.state

        max_sites = self.max_sites

        href = self.href

        brand: None | str | Unset
        if isinstance(self.brand, Unset):
            brand = UNSET
        elif isinstance(self.brand, UUID):
            brand = str(self.brand)
        else:
            brand = self.brand

        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user

        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        breakout = self.breakout

        breakout_ip: None | str | Unset
        if isinstance(self.breakout_ip, Unset):
            breakout_ip = UNSET
        else:
            breakout_ip = self.breakout_ip

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        removed_at: None | str | Unset
        if isinstance(self.removed_at, Unset):
            removed_at = UNSET
        elif isinstance(self.removed_at, datetime.datetime):
            removed_at = self.removed_at.isoformat()
        else:
            removed_at = self.removed_at

        sites: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sites, Unset):
            sites = []
            for sites_item_data in self.sites:
                sites_item = sites_item_data.to_dict()
                sites.append(sites_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
            "kind": kind,
            "state": state,
            "maxSites": max_sites,
        })
        if href is not UNSET:
            field_dict["href"] = href
        if brand is not UNSET:
            field_dict["brand"] = brand
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if breakout is not UNSET:
            field_dict["breakout"] = breakout
        if breakout_ip is not UNSET:
            field_dict["breakoutIp"] = breakout_ip
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if removed_at is not UNSET:
            field_dict["removedAt"] = removed_at
        if sites is not UNSET:
            field_dict["sites"] = sites

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.private_network_site import PrivateNetworkSite # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        name = d.pop("name")

        kind = check_private_network_kind(d.pop("kind"))




        state = check_private_network_state(d.pop("state"))




        max_sites = d.pop("maxSites")

        href = d.pop("href", UNSET)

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


        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


        def _parse_external_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_ref = _parse_external_ref(d.pop("externalRef", UNSET))


        _metadata = d.pop("metadata", UNSET)
        metadata: Metadata | Unset
        if isinstance(_metadata,  Unset):
            metadata = UNSET
        else:
            metadata = Metadata.from_dict(_metadata)




        breakout = d.pop("breakout", UNSET)

        def _parse_breakout_ip(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        breakout_ip = _parse_breakout_ip(d.pop("breakoutIp", UNSET))


        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("createdAt", UNSET))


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


        _sites = d.pop("sites", UNSET)
        sites: list[PrivateNetworkSite] | Unset = UNSET
        if _sites is not UNSET:
            sites = []
            for sites_item_data in _sites:
                sites_item = PrivateNetworkSite.from_dict(sites_item_data)



                sites.append(sites_item)


        private_network = cls(
            id=id,
            name=name,
            kind=kind,
            state=state,
            max_sites=max_sites,
            href=href,
            brand=brand,
            end_user=end_user,
            external_ref=external_ref,
            metadata=metadata,
            breakout=breakout,
            breakout_ip=breakout_ip,
            created_at=created_at,
            removed_at=removed_at,
            sites=sites,
        )


        private_network.additional_properties = d
        return private_network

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
