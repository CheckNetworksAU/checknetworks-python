from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.transit_order_burst_policy import check_transit_order_burst_policy
from ..models.transit_order_burst_policy import TransitOrderBurstPolicy
from ..models.transit_order_export_policy_type_1 import check_transit_order_export_policy_type_1
from ..models.transit_order_export_policy_type_1 import TransitOrderExportPolicyType1
from ..models.transit_order_export_policy_type_2_type_1 import check_transit_order_export_policy_type_2_type_1
from ..models.transit_order_export_policy_type_2_type_1 import TransitOrderExportPolicyType2Type1
from ..models.transit_order_export_policy_type_3_type_1 import check_transit_order_export_policy_type_3_type_1
from ..models.transit_order_export_policy_type_3_type_1 import TransitOrderExportPolicyType3Type1
from ..models.transit_order_handoff import check_transit_order_handoff
from ..models.transit_order_handoff import TransitOrderHandoff
from ..models.transit_order_mode import check_transit_order_mode
from ..models.transit_order_mode import TransitOrderMode
from ..models.transit_order_placed_via import check_transit_order_placed_via
from ..models.transit_order_placed_via import TransitOrderPlacedVia
from ..models.transit_order_port_speed_mbps import check_transit_order_port_speed_mbps
from ..models.transit_order_port_speed_mbps import TransitOrderPortSpeedMbps
from ..models.transit_order_status import check_transit_order_status
from ..models.transit_order_status import TransitOrderStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata
  from ..models.transit_order_accepted_prefixes_type_0 import TransitOrderAcceptedPrefixesType0
  from ..models.transit_order_offering_type_0 import TransitOrderOfferingType0
  from ..models.transit_order_service_type_0 import TransitOrderServiceType0





T = TypeVar("T", bound="TransitOrder")



@_attrs_define
class TransitOrder:
    """ An IP transit order. We build it as soon as it is placed: we check it, assign the addressing and set up our side.
    `service` names the service it became once it is set up. It then waits for you to connect.

        Attributes:
            id (UUID):
            order_reference (str):  Example: TRO-7K2M9Q.
            status (TransitOrderStatus): Where an IP transit order is. `awaiting_approval` is an order for a port faster
                than 10G that has no price for your account yet: nothing is built until we approve it, which places it, or
                decline it, which cancels it with `declinedReason`. `placed`, then `validating` while we check it, `staging`
                while we set up our side, `awaiting_connection` until you connect, `connected` once we see your side, and
                `completed` once the service is live. `exception` means our staff are looking at it, and `cancelled` that it
                will not go ahead.
            mode (TransitOrderMode): `static` routes an assignment of our addresses to you. `bgp` peers with your network.
            handoff (TransitOrderHandoff):
            offering (None | TransitOrderOfferingType0): The delivery option it was ordered on.
            commit_mbps (int):
            port_speed_mbps (TransitOrderPortSpeedMbps): The port the service is handed over on. 10G is included; a faster
                port is billed monthly.
            burst_policy (TransitOrderBurstPolicy): `none` is commit only. `burst_95th` may burst above the commit, and the
                month's 95th percentile above it is billed.
            requested_prefix_v4 (None | str): For a static order, the size of the IPv4 assignment asked for, such as `/29`.
            included_prefix_v6 (str): The IPv6 the service includes at no charge: a `/127` link to us for a BGP order's IPv6
                session, a `/48` routed to you for a static order. Example: /48.
            peer_asn (int | None): For a BGP order, your AS number.
            as_set (None | str): For a BGP order, the AS-SET we filter your routes on, when you gave one.
            prefixes (list[str]): For a BGP order, the prefixes you listed for us to accept, as you gave them. Empty when
                you gave an AS-SET instead, and on a static order. Example: ['203.0.113.0/24'].
            accepted_prefixes (None | TransitOrderAcceptedPrefixesType0): For a BGP order, what we found you may announce
                when we checked the order against the routing registry (IRR) and RPKI, as the portal's Accepted Prefixes card
                shows it. Null until the order is checked, and on a static order. This is the check made when the order was
                built: the routes we refuse now are in `GET /transit/services/{serviceNumber}/status`.
            export_policy (None | TransitOrderExportPolicyType1 | TransitOrderExportPolicyType2Type1 |
                TransitOrderExportPolicyType3Type1): For a BGP order, the routes we send you. `full` is the full table,
                `default` a default route only, `partial` our customers' and peering routes.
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
            service (None | TransitOrderServiceType0): The service the order became, or null until it is set up.
            placed_via (TransitOrderPlacedVia): Where the order was placed. `wholesale` is the portal; `staff` is our staff,
                for you.
            placed_at (datetime.datetime | None):
            completed_at (datetime.datetime | None):
            cancelled_at (datetime.datetime | None):
            declined_reason (None | str): Why we declined an order held for approval. Null on any other order. Example: We
                cannot hand off 100G at that facility..
            created_at (datetime.datetime):
            updated_at (datetime.datetime):
            brand (None | Unset | UUID): The brand it belongs to, by its id from `GET /brands`. Null when it belongs to no
                brand. Example: 0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10.
     """

    id: UUID
    order_reference: str
    status: TransitOrderStatus
    mode: TransitOrderMode
    handoff: TransitOrderHandoff
    offering: None | TransitOrderOfferingType0
    commit_mbps: int
    port_speed_mbps: TransitOrderPortSpeedMbps
    burst_policy: TransitOrderBurstPolicy
    requested_prefix_v4: None | str
    included_prefix_v6: str
    peer_asn: int | None
    as_set: None | str
    prefixes: list[str]
    accepted_prefixes: None | TransitOrderAcceptedPrefixesType0
    export_policy: None | TransitOrderExportPolicyType1 | TransitOrderExportPolicyType2Type1 | TransitOrderExportPolicyType3Type1
    external_ref: None | str
    metadata: Metadata
    service: None | TransitOrderServiceType0
    placed_via: TransitOrderPlacedVia
    placed_at: datetime.datetime | None
    completed_at: datetime.datetime | None
    cancelled_at: datetime.datetime | None
    declined_reason: None | str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    brand: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.transit_order_accepted_prefixes_type_0 import TransitOrderAcceptedPrefixesType0 # noqa: PLC0415
        from ..models.transit_order_offering_type_0 import TransitOrderOfferingType0 # noqa: PLC0415
        from ..models.transit_order_service_type_0 import TransitOrderServiceType0 # noqa: PLC0415
        id = str(self.id)

        order_reference = self.order_reference

        status: str = self.status

        mode: str = self.mode

        handoff: str = self.handoff

        offering: dict[str, Any] | None
        if isinstance(self.offering, TransitOrderOfferingType0):
            offering = self.offering.to_dict()
        else:
            offering = self.offering

        commit_mbps = self.commit_mbps

        port_speed_mbps: int = self.port_speed_mbps

        burst_policy: str = self.burst_policy

        requested_prefix_v4: None | str
        requested_prefix_v4 = self.requested_prefix_v4

        included_prefix_v6 = self.included_prefix_v6

        peer_asn: int | None
        peer_asn = self.peer_asn

        as_set: None | str
        as_set = self.as_set

        prefixes = self.prefixes



        accepted_prefixes: dict[str, Any] | None
        if isinstance(self.accepted_prefixes, TransitOrderAcceptedPrefixesType0):
            accepted_prefixes = self.accepted_prefixes.to_dict()
        else:
            accepted_prefixes = self.accepted_prefixes

        export_policy: None | str
        if isinstance(self.export_policy, str):
            export_policy = self.export_policy
        elif isinstance(self.export_policy, str):
            export_policy = self.export_policy
        elif isinstance(self.export_policy, str):
            export_policy = self.export_policy
        else:
            export_policy = self.export_policy

        external_ref: None | str
        external_ref = self.external_ref

        metadata = self.metadata.to_dict()

        service: dict[str, Any] | None
        if isinstance(self.service, TransitOrderServiceType0):
            service = self.service.to_dict()
        else:
            service = self.service

        placed_via: str = self.placed_via

        placed_at: None | str
        if isinstance(self.placed_at, datetime.datetime):
            placed_at = self.placed_at.isoformat()
        else:
            placed_at = self.placed_at

        completed_at: None | str
        if isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        cancelled_at: None | str
        if isinstance(self.cancelled_at, datetime.datetime):
            cancelled_at = self.cancelled_at.isoformat()
        else:
            cancelled_at = self.cancelled_at

        declined_reason: None | str
        declined_reason = self.declined_reason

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
            "orderReference": order_reference,
            "status": status,
            "mode": mode,
            "handoff": handoff,
            "offering": offering,
            "commitMbps": commit_mbps,
            "portSpeedMbps": port_speed_mbps,
            "burstPolicy": burst_policy,
            "requestedPrefixV4": requested_prefix_v4,
            "includedPrefixV6": included_prefix_v6,
            "peerAsn": peer_asn,
            "asSet": as_set,
            "prefixes": prefixes,
            "acceptedPrefixes": accepted_prefixes,
            "exportPolicy": export_policy,
            "externalRef": external_ref,
            "metadata": metadata,
            "service": service,
            "placedVia": placed_via,
            "placedAt": placed_at,
            "completedAt": completed_at,
            "cancelledAt": cancelled_at,
            "declinedReason": declined_reason,
            "createdAt": created_at,
            "updatedAt": updated_at,
        })
        if brand is not UNSET:
            field_dict["brand"] = brand

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.transit_order_accepted_prefixes_type_0 import TransitOrderAcceptedPrefixesType0 # noqa: PLC0415
        from ..models.transit_order_offering_type_0 import TransitOrderOfferingType0 # noqa: PLC0415
        from ..models.transit_order_service_type_0 import TransitOrderServiceType0 # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        order_reference = d.pop("orderReference")

        status = check_transit_order_status(d.pop("status"))




        mode = check_transit_order_mode(d.pop("mode"))




        handoff = check_transit_order_handoff(d.pop("handoff"))




        def _parse_offering(data: object) -> None | TransitOrderOfferingType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                offering_type_0 = TransitOrderOfferingType0.from_dict(data)



                return offering_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TransitOrderOfferingType0, data)

        offering = _parse_offering(d.pop("offering"))


        commit_mbps = d.pop("commitMbps")

        port_speed_mbps = check_transit_order_port_speed_mbps(d.pop("portSpeedMbps"))




        burst_policy = check_transit_order_burst_policy(d.pop("burstPolicy"))




        def _parse_requested_prefix_v4(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        requested_prefix_v4 = _parse_requested_prefix_v4(d.pop("requestedPrefixV4"))


        included_prefix_v6 = d.pop("includedPrefixV6")

        def _parse_peer_asn(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        peer_asn = _parse_peer_asn(d.pop("peerAsn"))


        def _parse_as_set(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        as_set = _parse_as_set(d.pop("asSet"))


        prefixes = cast(list[str], d.pop("prefixes"))


        def _parse_accepted_prefixes(data: object) -> None | TransitOrderAcceptedPrefixesType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                accepted_prefixes_type_0 = TransitOrderAcceptedPrefixesType0.from_dict(data)



                return accepted_prefixes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TransitOrderAcceptedPrefixesType0, data)

        accepted_prefixes = _parse_accepted_prefixes(d.pop("acceptedPrefixes"))


        def _parse_export_policy(data: object) -> None | TransitOrderExportPolicyType1 | TransitOrderExportPolicyType2Type1 | TransitOrderExportPolicyType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                export_policy_type_1 = check_transit_order_export_policy_type_1(data)



                return export_policy_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                export_policy_type_2_type_1 = check_transit_order_export_policy_type_2_type_1(data)



                return export_policy_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                export_policy_type_3_type_1 = check_transit_order_export_policy_type_3_type_1(data)



                return export_policy_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TransitOrderExportPolicyType1 | TransitOrderExportPolicyType2Type1 | TransitOrderExportPolicyType3Type1, data)

        export_policy = _parse_export_policy(d.pop("exportPolicy"))


        def _parse_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_ref = _parse_external_ref(d.pop("externalRef"))


        metadata = Metadata.from_dict(d.pop("metadata"))




        def _parse_service(data: object) -> None | TransitOrderServiceType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                service_type_0 = TransitOrderServiceType0.from_dict(data)



                return service_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TransitOrderServiceType0, data)

        service = _parse_service(d.pop("service"))


        placed_via = check_transit_order_placed_via(d.pop("placedVia"))




        def _parse_placed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                placed_at_type_0 = datetime.datetime.fromisoformat(data)



                return placed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        placed_at = _parse_placed_at(d.pop("placedAt"))


        def _parse_completed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)



                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        completed_at = _parse_completed_at(d.pop("completedAt"))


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


        def _parse_declined_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        declined_reason = _parse_declined_reason(d.pop("declinedReason"))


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


        transit_order = cls(
            id=id,
            order_reference=order_reference,
            status=status,
            mode=mode,
            handoff=handoff,
            offering=offering,
            commit_mbps=commit_mbps,
            port_speed_mbps=port_speed_mbps,
            burst_policy=burst_policy,
            requested_prefix_v4=requested_prefix_v4,
            included_prefix_v6=included_prefix_v6,
            peer_asn=peer_asn,
            as_set=as_set,
            prefixes=prefixes,
            accepted_prefixes=accepted_prefixes,
            export_policy=export_policy,
            external_ref=external_ref,
            metadata=metadata,
            service=service,
            placed_via=placed_via,
            placed_at=placed_at,
            completed_at=completed_at,
            cancelled_at=cancelled_at,
            declined_reason=declined_reason,
            created_at=created_at,
            updated_at=updated_at,
            brand=brand,
        )


        transit_order.additional_properties = d
        return transit_order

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
