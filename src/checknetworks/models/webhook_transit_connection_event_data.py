from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata





T = TypeVar("T", bound="WebhookTransitConnectionEventData")



@_attrs_define
class WebhookTransitConnectionEventData:
    """ 
        Attributes:
            service_id (UUID): The service's `id`. Watch the service by this id with `POST /watch`.
            service_number (str): The service's number. `GET /transit/services/{serviceNumber}` reads the service and `GET
                /transit/services/{serviceNumber}/bgp-session` its BGP session. Example: IPT612021859279.
            peer (None | str): On `transit.sessionDown` and `transit.sessionUp`, your end of the session that went down or
                came back: `peerAddressV4` or `peerAddressV6` on the BGP session. Null on the link events. Example: 203.0.113.2.
            vlan (int | None): On `transit.linkDown` and `transit.linkUp`, the service's VLAN, as `vlan` on the service.
                Null on the session events. Example: 3001.
            occurred_at (datetime.datetime): When our border router's alert reached us.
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
     """

    service_id: UUID
    service_number: str
    peer: None | str
    vlan: int | None
    occurred_at: datetime.datetime
    external_ref: None | str
    metadata: Metadata
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        service_id = str(self.service_id)

        service_number = self.service_number

        peer: None | str
        peer = self.peer

        vlan: int | None
        vlan = self.vlan

        occurred_at = self.occurred_at.isoformat()

        external_ref: None | str
        external_ref = self.external_ref

        metadata = self.metadata.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceId": service_id,
            "serviceNumber": service_number,
            "peer": peer,
            "vlan": vlan,
            "occurredAt": occurred_at,
            "externalRef": external_ref,
            "metadata": metadata,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        service_id = UUID(d.pop("serviceId"))




        service_number = d.pop("serviceNumber")

        def _parse_peer(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        peer = _parse_peer(d.pop("peer"))


        def _parse_vlan(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        vlan = _parse_vlan(d.pop("vlan"))


        occurred_at = datetime.datetime.fromisoformat(d.pop("occurredAt"))




        def _parse_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_ref = _parse_external_ref(d.pop("externalRef"))


        metadata = Metadata.from_dict(d.pop("metadata"))




        webhook_transit_connection_event_data = cls(
            service_id=service_id,
            service_number=service_number,
            peer=peer,
            vlan=vlan,
            occurred_at=occurred_at,
            external_ref=external_ref,
            metadata=metadata,
        )


        webhook_transit_connection_event_data.additional_properties = d
        return webhook_transit_connection_event_data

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
