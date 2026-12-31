from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.transit_service_burst_policy import check_transit_service_burst_policy
from ..models.transit_service_burst_policy import TransitServiceBurstPolicy
from ..models.transit_service_handoff import check_transit_service_handoff
from ..models.transit_service_handoff import TransitServiceHandoff
from ..models.transit_service_mode import check_transit_service_mode
from ..models.transit_service_mode import TransitServiceMode
from ..models.transit_service_state import check_transit_service_state
from ..models.transit_service_state import TransitServiceState
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata
  from ..models.transit_service_linknet_type_0 import TransitServiceLinknetType0
  from ..models.transit_service_offering_type_0 import TransitServiceOfferingType0
  from ..models.transit_service_prefixes_item import TransitServicePrefixesItem





T = TypeVar("T", bound="TransitService")



@_attrs_define
class TransitService:
    """ An IP transit service, as the portal's service page shows it.

        Attributes:
            id (UUID):
            service_number (str): The service's number. The `/transit/services/{serviceNumber}` routes take it. Example:
                IPT612021859279.
            state (TransitServiceState):
            mode (TransitServiceMode):
            handoff (TransitServiceHandoff):
            offering (None | TransitServiceOfferingType0): The delivery option it was ordered on.
            service_address (None | str): Where the service is handed over.
            commit_mbps (int):
            port_speed_mbps (int | None):
            burst_policy (TransitServiceBurstPolicy):
            burst_limit_mbps (int | None): The most a burstable service may carry, in Mbps. Traffic above it is held to it.
            vlan (int | None): The VLAN the service is handed over on, once set up.
            linknet (None | TransitServiceLinknetType0): For a BGP service, the link to us each session runs over: an IPv4
                `/31` and an IPv6 `/127`, included at no charge. Each end is an address with its prefix length. Null for a
                static service.
            prefixes (list[TransitServicePrefixesItem]): The service's prefixes. `assigned` are our addresses routed to you;
                a static service has an IPv6 `/48` beside its IPv4 block, included at no charge. `announced` are yours,
                announced over BGP. `linknet` is the link between our router and yours, with `localAddress` our end and
                `peerAddress` yours.
            has_loa (bool): Whether the service has a Letter of Authority, for ordering a cross-connect at the data centre.
                `GET /transit/services/{serviceNumber}/loa` downloads it.
            loa_issued_at (datetime.datetime | None): When the Letter of Authority was issued, or null when there is none.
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
            live_at (datetime.datetime | None):
            cancelled_at (datetime.datetime | None):
            created_at (datetime.datetime):
            updated_at (datetime.datetime):
            brand (None | Unset | UUID): The brand it belongs to, by its id from `GET /brands`. Null when it belongs to no
                brand. Example: 0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10.
     """

    id: UUID
    service_number: str
    state: TransitServiceState
    mode: TransitServiceMode
    handoff: TransitServiceHandoff
    offering: None | TransitServiceOfferingType0
    service_address: None | str
    commit_mbps: int
    port_speed_mbps: int | None
    burst_policy: TransitServiceBurstPolicy
    burst_limit_mbps: int | None
    vlan: int | None
    linknet: None | TransitServiceLinknetType0
    prefixes: list[TransitServicePrefixesItem]
    has_loa: bool
    loa_issued_at: datetime.datetime | None
    external_ref: None | str
    metadata: Metadata
    live_at: datetime.datetime | None
    cancelled_at: datetime.datetime | None
    created_at: datetime.datetime
    updated_at: datetime.datetime
    brand: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.transit_service_linknet_type_0 import TransitServiceLinknetType0 # noqa: PLC0415
        from ..models.transit_service_offering_type_0 import TransitServiceOfferingType0 # noqa: PLC0415
        from ..models.transit_service_prefixes_item import TransitServicePrefixesItem # noqa: PLC0415
        id = str(self.id)

        service_number = self.service_number

        state: str = self.state

        mode: str = self.mode

        handoff: str = self.handoff

        offering: dict[str, Any] | None
        if isinstance(self.offering, TransitServiceOfferingType0):
            offering = self.offering.to_dict()
        else:
            offering = self.offering

        service_address: None | str
        service_address = self.service_address

        commit_mbps = self.commit_mbps

        port_speed_mbps: int | None
        port_speed_mbps = self.port_speed_mbps

        burst_policy: str = self.burst_policy

        burst_limit_mbps: int | None
        burst_limit_mbps = self.burst_limit_mbps

        vlan: int | None
        vlan = self.vlan

        linknet: dict[str, Any] | None
        if isinstance(self.linknet, TransitServiceLinknetType0):
            linknet = self.linknet.to_dict()
        else:
            linknet = self.linknet

        prefixes = []
        for prefixes_item_data in self.prefixes:
            prefixes_item = prefixes_item_data.to_dict()
            prefixes.append(prefixes_item)



        has_loa = self.has_loa

        loa_issued_at: None | str
        if isinstance(self.loa_issued_at, datetime.datetime):
            loa_issued_at = self.loa_issued_at.isoformat()
        else:
            loa_issued_at = self.loa_issued_at

        external_ref: None | str
        external_ref = self.external_ref

        metadata = self.metadata.to_dict()

        live_at: None | str
        if isinstance(self.live_at, datetime.datetime):
            live_at = self.live_at.isoformat()
        else:
            live_at = self.live_at

        cancelled_at: None | str
        if isinstance(self.cancelled_at, datetime.datetime):
            cancelled_at = self.cancelled_at.isoformat()
        else:
            cancelled_at = self.cancelled_at

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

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
            "serviceNumber": service_number,
            "state": state,
            "mode": mode,
            "handoff": handoff,
            "offering": offering,
            "serviceAddress": service_address,
            "commitMbps": commit_mbps,
            "portSpeedMbps": port_speed_mbps,
            "burstPolicy": burst_policy,
            "burstLimitMbps": burst_limit_mbps,
            "vlan": vlan,
            "linknet": linknet,
            "prefixes": prefixes,
            "hasLoa": has_loa,
            "loaIssuedAt": loa_issued_at,
            "externalRef": external_ref,
            "metadata": metadata,
            "liveAt": live_at,
            "cancelledAt": cancelled_at,
            "createdAt": created_at,
            "updatedAt": updated_at,
        })
        if brand is not UNSET:
            field_dict["brand"] = brand

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.transit_service_linknet_type_0 import TransitServiceLinknetType0 # noqa: PLC0415
        from ..models.transit_service_offering_type_0 import TransitServiceOfferingType0 # noqa: PLC0415
        from ..models.transit_service_prefixes_item import TransitServicePrefixesItem # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        service_number = d.pop("serviceNumber")

        state = check_transit_service_state(d.pop("state"))




        mode = check_transit_service_mode(d.pop("mode"))




        handoff = check_transit_service_handoff(d.pop("handoff"))




        def _parse_offering(data: object) -> None | TransitServiceOfferingType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                offering_type_0 = TransitServiceOfferingType0.from_dict(data)



                return offering_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TransitServiceOfferingType0, data)

        offering = _parse_offering(d.pop("offering"))


        def _parse_service_address(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_address = _parse_service_address(d.pop("serviceAddress"))


        commit_mbps = d.pop("commitMbps")

        def _parse_port_speed_mbps(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        port_speed_mbps = _parse_port_speed_mbps(d.pop("portSpeedMbps"))


        burst_policy = check_transit_service_burst_policy(d.pop("burstPolicy"))




        def _parse_burst_limit_mbps(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        burst_limit_mbps = _parse_burst_limit_mbps(d.pop("burstLimitMbps"))


        def _parse_vlan(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        vlan = _parse_vlan(d.pop("vlan"))


        def _parse_linknet(data: object) -> None | TransitServiceLinknetType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                linknet_type_0 = TransitServiceLinknetType0.from_dict(data)



                return linknet_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TransitServiceLinknetType0, data)

        linknet = _parse_linknet(d.pop("linknet"))


        prefixes = []
        _prefixes = d.pop("prefixes")
        for prefixes_item_data in (_prefixes):
            prefixes_item = TransitServicePrefixesItem.from_dict(prefixes_item_data)



            prefixes.append(prefixes_item)


        has_loa = d.pop("hasLoa")

        def _parse_loa_issued_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                loa_issued_at_type_0 = datetime.datetime.fromisoformat(data)



                return loa_issued_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        loa_issued_at = _parse_loa_issued_at(d.pop("loaIssuedAt"))


        def _parse_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_ref = _parse_external_ref(d.pop("externalRef"))


        metadata = Metadata.from_dict(d.pop("metadata"))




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


        def _parse_cancelled_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cancelled_at_type_0 = datetime.datetime.fromisoformat(data)



                return cancelled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        cancelled_at = _parse_cancelled_at(d.pop("cancelledAt"))


        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))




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


        transit_service = cls(
            id=id,
            service_number=service_number,
            state=state,
            mode=mode,
            handoff=handoff,
            offering=offering,
            service_address=service_address,
            commit_mbps=commit_mbps,
            port_speed_mbps=port_speed_mbps,
            burst_policy=burst_policy,
            burst_limit_mbps=burst_limit_mbps,
            vlan=vlan,
            linknet=linknet,
            prefixes=prefixes,
            has_loa=has_loa,
            loa_issued_at=loa_issued_at,
            external_ref=external_ref,
            metadata=metadata,
            live_at=live_at,
            cancelled_at=cancelled_at,
            created_at=created_at,
            updated_at=updated_at,
            brand=brand,
        )


        transit_service.additional_properties = d
        return transit_service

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
