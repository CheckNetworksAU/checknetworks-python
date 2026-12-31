from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_transit_order_body_burst_policy import check_create_transit_order_body_burst_policy
from ..models.create_transit_order_body_burst_policy import CreateTransitOrderBodyBurstPolicy
from ..models.create_transit_order_body_export_policy import check_create_transit_order_body_export_policy
from ..models.create_transit_order_body_export_policy import CreateTransitOrderBodyExportPolicy
from ..models.create_transit_order_body_mode import check_create_transit_order_body_mode
from ..models.create_transit_order_body_mode import CreateTransitOrderBodyMode
from ..models.create_transit_order_body_port_speed_mbps import check_create_transit_order_body_port_speed_mbps
from ..models.create_transit_order_body_port_speed_mbps import CreateTransitOrderBodyPortSpeedMbps
from ..models.create_transit_order_body_requested_prefix_v4_type_1 import check_create_transit_order_body_requested_prefix_v4_type_1
from ..models.create_transit_order_body_requested_prefix_v4_type_1 import CreateTransitOrderBodyRequestedPrefixV4Type1
from ..models.create_transit_order_body_requested_prefix_v4_type_2_type_1 import check_create_transit_order_body_requested_prefix_v4_type_2_type_1
from ..models.create_transit_order_body_requested_prefix_v4_type_2_type_1 import CreateTransitOrderBodyRequestedPrefixV4Type2Type1
from ..models.create_transit_order_body_requested_prefix_v4_type_3_type_1 import check_create_transit_order_body_requested_prefix_v4_type_3_type_1
from ..models.create_transit_order_body_requested_prefix_v4_type_3_type_1 import CreateTransitOrderBodyRequestedPrefixV4Type3Type1
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.metadata import Metadata





T = TypeVar("T", bound="CreateTransitOrderBody")



@_attrs_define
class CreateTransitOrderBody:
    """ 
        Attributes:
            offering_id (UUID): The delivery option's `id`, from `GET /transit/offerings`.
            mode (CreateTransitOrderBodyMode):
            commit_mbps (int):  Example: 500.
            port_speed_mbps (CreateTransitOrderBodyPortSpeedMbps | Unset): The port to hand the service over on. 10G is
                included; a faster one is billed monthly. Default: 10000.
            burst_policy (CreateTransitOrderBodyBurstPolicy | Unset):  Default: 'none'.
            requested_prefix_v4 (CreateTransitOrderBodyRequestedPrefixV4Type1 |
                CreateTransitOrderBodyRequestedPrefixV4Type2Type1 | CreateTransitOrderBodyRequestedPrefixV4Type3Type1 | None |
                Unset): For a static order, the size of the IPv4 assignment. Required when `mode` is `static`.
            peer_asn (int | None | Unset): For a BGP order, your public AS number. Required when `mode` is `bgp`. Example:
                64500.
            as_set (None | str | Unset): For a BGP order, the AS-SET we filter your routes on, such as `AS-EXAMPLE` or
                `AS64500:AS-CUSTOMERS`.
            prefixes (list[str] | None | Unset): For a BGP order with no AS-SET, the prefixes you will announce. Example:
                ['198.51.100.0/24'].
            export_policy (CreateTransitOrderBodyExportPolicy | Unset): For a BGP order, the routes we send you. `full` is
                the full table, `default` a default route only, `partial` our customers' and peering routes. Default: 'full'.
            asn_proof_id (int | None | Unset): For a BGP order, the `id` of the proof that passed for `peerAsn`. Example:
                812.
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

    offering_id: UUID
    mode: CreateTransitOrderBodyMode
    commit_mbps: int
    port_speed_mbps: CreateTransitOrderBodyPortSpeedMbps | Unset = 10000
    burst_policy: CreateTransitOrderBodyBurstPolicy | Unset = 'none'
    requested_prefix_v4: CreateTransitOrderBodyRequestedPrefixV4Type1 | CreateTransitOrderBodyRequestedPrefixV4Type2Type1 | CreateTransitOrderBodyRequestedPrefixV4Type3Type1 | None | Unset = UNSET
    peer_asn: int | None | Unset = UNSET
    as_set: None | str | Unset = UNSET
    prefixes: list[str] | None | Unset = UNSET
    export_policy: CreateTransitOrderBodyExportPolicy | Unset = 'full'
    asn_proof_id: int | None | Unset = UNSET
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        offering_id = str(self.offering_id)

        mode: str = self.mode

        commit_mbps = self.commit_mbps

        port_speed_mbps: int | Unset = UNSET
        if not isinstance(self.port_speed_mbps, Unset):
            port_speed_mbps = self.port_speed_mbps


        burst_policy: str | Unset = UNSET
        if not isinstance(self.burst_policy, Unset):
            burst_policy = self.burst_policy


        requested_prefix_v4: None | str | Unset
        if isinstance(self.requested_prefix_v4, Unset):
            requested_prefix_v4 = UNSET
        elif isinstance(self.requested_prefix_v4, str):
            requested_prefix_v4 = self.requested_prefix_v4
        elif isinstance(self.requested_prefix_v4, str):
            requested_prefix_v4 = self.requested_prefix_v4
        elif isinstance(self.requested_prefix_v4, str):
            requested_prefix_v4 = self.requested_prefix_v4
        else:
            requested_prefix_v4 = self.requested_prefix_v4

        peer_asn: int | None | Unset
        if isinstance(self.peer_asn, Unset):
            peer_asn = UNSET
        else:
            peer_asn = self.peer_asn

        as_set: None | str | Unset
        if isinstance(self.as_set, Unset):
            as_set = UNSET
        else:
            as_set = self.as_set

        prefixes: list[str] | None | Unset
        if isinstance(self.prefixes, Unset):
            prefixes = UNSET
        elif isinstance(self.prefixes, list):
            prefixes = self.prefixes


        else:
            prefixes = self.prefixes

        export_policy: str | Unset = UNSET
        if not isinstance(self.export_policy, Unset):
            export_policy = self.export_policy


        asn_proof_id: int | None | Unset
        if isinstance(self.asn_proof_id, Unset):
            asn_proof_id = UNSET
        else:
            asn_proof_id = self.asn_proof_id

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
            "offeringId": offering_id,
            "mode": mode,
            "commitMbps": commit_mbps,
        })
        if port_speed_mbps is not UNSET:
            field_dict["portSpeedMbps"] = port_speed_mbps
        if burst_policy is not UNSET:
            field_dict["burstPolicy"] = burst_policy
        if requested_prefix_v4 is not UNSET:
            field_dict["requestedPrefixV4"] = requested_prefix_v4
        if peer_asn is not UNSET:
            field_dict["peerAsn"] = peer_asn
        if as_set is not UNSET:
            field_dict["asSet"] = as_set
        if prefixes is not UNSET:
            field_dict["prefixes"] = prefixes
        if export_policy is not UNSET:
            field_dict["exportPolicy"] = export_policy
        if asn_proof_id is not UNSET:
            field_dict["asnProofId"] = asn_proof_id
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        offering_id = UUID(d.pop("offeringId"))




        mode = check_create_transit_order_body_mode(d.pop("mode"))




        commit_mbps = d.pop("commitMbps")

        _port_speed_mbps = d.pop("portSpeedMbps", UNSET)
        port_speed_mbps: CreateTransitOrderBodyPortSpeedMbps | Unset
        if isinstance(_port_speed_mbps,  Unset):
            port_speed_mbps = UNSET
        else:
            port_speed_mbps = check_create_transit_order_body_port_speed_mbps(_port_speed_mbps)




        _burst_policy = d.pop("burstPolicy", UNSET)
        burst_policy: CreateTransitOrderBodyBurstPolicy | Unset
        if isinstance(_burst_policy,  Unset):
            burst_policy = UNSET
        else:
            burst_policy = check_create_transit_order_body_burst_policy(_burst_policy)




        def _parse_requested_prefix_v4(data: object) -> CreateTransitOrderBodyRequestedPrefixV4Type1 | CreateTransitOrderBodyRequestedPrefixV4Type2Type1 | CreateTransitOrderBodyRequestedPrefixV4Type3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                requested_prefix_v4_type_1 = check_create_transit_order_body_requested_prefix_v4_type_1(data)



                return requested_prefix_v4_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                requested_prefix_v4_type_2_type_1 = check_create_transit_order_body_requested_prefix_v4_type_2_type_1(data)



                return requested_prefix_v4_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                requested_prefix_v4_type_3_type_1 = check_create_transit_order_body_requested_prefix_v4_type_3_type_1(data)



                return requested_prefix_v4_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateTransitOrderBodyRequestedPrefixV4Type1 | CreateTransitOrderBodyRequestedPrefixV4Type2Type1 | CreateTransitOrderBodyRequestedPrefixV4Type3Type1 | None | Unset, data)

        requested_prefix_v4 = _parse_requested_prefix_v4(d.pop("requestedPrefixV4", UNSET))


        def _parse_peer_asn(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        peer_asn = _parse_peer_asn(d.pop("peerAsn", UNSET))


        def _parse_as_set(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        as_set = _parse_as_set(d.pop("asSet", UNSET))


        def _parse_prefixes(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                prefixes_type_0 = cast(list[str], data)

                return prefixes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        prefixes = _parse_prefixes(d.pop("prefixes", UNSET))


        _export_policy = d.pop("exportPolicy", UNSET)
        export_policy: CreateTransitOrderBodyExportPolicy | Unset
        if isinstance(_export_policy,  Unset):
            export_policy = UNSET
        else:
            export_policy = check_create_transit_order_body_export_policy(_export_policy)




        def _parse_asn_proof_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        asn_proof_id = _parse_asn_proof_id(d.pop("asnProofId", UNSET))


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


        create_transit_order_body = cls(
            offering_id=offering_id,
            mode=mode,
            commit_mbps=commit_mbps,
            port_speed_mbps=port_speed_mbps,
            burst_policy=burst_policy,
            requested_prefix_v4=requested_prefix_v4,
            peer_asn=peer_asn,
            as_set=as_set,
            prefixes=prefixes,
            export_policy=export_policy,
            asn_proof_id=asn_proof_id,
            external_ref=external_ref,
            metadata=metadata,
        )


        create_transit_order_body.additional_properties = d
        return create_transit_order_body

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
