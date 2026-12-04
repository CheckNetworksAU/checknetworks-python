from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.transit_offering_handoff import check_transit_offering_handoff
from ..models.transit_offering_handoff import TransitOfferingHandoff
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.transit_offering_ports_item import TransitOfferingPortsItem





T = TypeVar("T", bound="TransitOffering")



@_attrs_define
class TransitOffering:
    """ A delivery option you may order IP transit on, as the portal's Order IP Transit page offers it, priced for your
    account. The commit is billed monthly at `commitRatePerMbps` for each Mbps committed. On a burstable service, each
    Mbps of the month's 95th percentile above the commit is billed at `burstRatePerMbps`.

        Attributes:
            id (UUID): The offering's id, as `POST /transit/orders` takes it in `offeringId`.
            name (str):  Example: Equinix SY1 cross connect.
            handoff (TransitOfferingHandoff): How the service is handed to you. `local` is a port in our rack, `xc` a cross
                connect, `vll` a virtual leased line.
            facility (None | str): The data centre the service is handed over in. Example: Equinix SY1.
            capacity_mbps (int | None): The most this offering can commit to, in Mbps, or null for no limit below the port's
                speed.
            bursts (bool): Whether a service on this offering may burst above its commit. False means commit only.
            term_months (int | None): The minimum term in months, or null for none.
            currency (str):  Example: AUD.
            priced (bool): False when your price book does not price this offering yet. Ask us before ordering on it.
            commit_rate_per_mbps_ex_gst (None | str): The monthly price of each Mbps committed, in dollars ex GST. Example:
                0.50.
            commit_rate_per_mbps_gst (None | str):  Example: 0.05.
            commit_rate_per_mbps_inc_gst (None | str):  Example: 0.55.
            burst_rate_per_mbps_ex_gst (None | str): The price of each Mbps of the month's 95th percentile above the commit,
                in dollars ex GST. Null on a commit-only offering. Example: 0.60.
            burst_rate_per_mbps_gst (None | str):  Example: 0.06.
            burst_rate_per_mbps_inc_gst (None | str):  Example: 0.66.
            ports (list[TransitOfferingPortsItem]): The ports you may order on, as `portSpeedMbps` on `POST /transit/orders`
                takes them. 10G is included. A faster port is billed monthly; while it has no price for your account, an order
                on it waits for us to approve it (`awaiting_approval`).
     """

    id: UUID
    name: str
    handoff: TransitOfferingHandoff
    facility: None | str
    capacity_mbps: int | None
    bursts: bool
    term_months: int | None
    currency: str
    priced: bool
    commit_rate_per_mbps_ex_gst: None | str
    commit_rate_per_mbps_gst: None | str
    commit_rate_per_mbps_inc_gst: None | str
    burst_rate_per_mbps_ex_gst: None | str
    burst_rate_per_mbps_gst: None | str
    burst_rate_per_mbps_inc_gst: None | str
    ports: list[TransitOfferingPortsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.transit_offering_ports_item import TransitOfferingPortsItem # noqa: PLC0415
        id = str(self.id)

        name = self.name

        handoff: str = self.handoff

        facility: None | str
        facility = self.facility

        capacity_mbps: int | None
        capacity_mbps = self.capacity_mbps

        bursts = self.bursts

        term_months: int | None
        term_months = self.term_months

        currency = self.currency

        priced = self.priced

        commit_rate_per_mbps_ex_gst: None | str
        commit_rate_per_mbps_ex_gst = self.commit_rate_per_mbps_ex_gst

        commit_rate_per_mbps_gst: None | str
        commit_rate_per_mbps_gst = self.commit_rate_per_mbps_gst

        commit_rate_per_mbps_inc_gst: None | str
        commit_rate_per_mbps_inc_gst = self.commit_rate_per_mbps_inc_gst

        burst_rate_per_mbps_ex_gst: None | str
        burst_rate_per_mbps_ex_gst = self.burst_rate_per_mbps_ex_gst

        burst_rate_per_mbps_gst: None | str
        burst_rate_per_mbps_gst = self.burst_rate_per_mbps_gst

        burst_rate_per_mbps_inc_gst: None | str
        burst_rate_per_mbps_inc_gst = self.burst_rate_per_mbps_inc_gst

        ports = []
        for ports_item_data in self.ports:
            ports_item = ports_item_data.to_dict()
            ports.append(ports_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
            "handoff": handoff,
            "facility": facility,
            "capacityMbps": capacity_mbps,
            "bursts": bursts,
            "termMonths": term_months,
            "currency": currency,
            "priced": priced,
            "commitRatePerMbpsExGst": commit_rate_per_mbps_ex_gst,
            "commitRatePerMbpsGst": commit_rate_per_mbps_gst,
            "commitRatePerMbpsIncGst": commit_rate_per_mbps_inc_gst,
            "burstRatePerMbpsExGst": burst_rate_per_mbps_ex_gst,
            "burstRatePerMbpsGst": burst_rate_per_mbps_gst,
            "burstRatePerMbpsIncGst": burst_rate_per_mbps_inc_gst,
            "ports": ports,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.transit_offering_ports_item import TransitOfferingPortsItem # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        name = d.pop("name")

        handoff = check_transit_offering_handoff(d.pop("handoff"))




        def _parse_facility(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        facility = _parse_facility(d.pop("facility"))


        def _parse_capacity_mbps(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        capacity_mbps = _parse_capacity_mbps(d.pop("capacityMbps"))


        bursts = d.pop("bursts")

        def _parse_term_months(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        term_months = _parse_term_months(d.pop("termMonths"))


        currency = d.pop("currency")

        priced = d.pop("priced")

        def _parse_commit_rate_per_mbps_ex_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        commit_rate_per_mbps_ex_gst = _parse_commit_rate_per_mbps_ex_gst(d.pop("commitRatePerMbpsExGst"))


        def _parse_commit_rate_per_mbps_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        commit_rate_per_mbps_gst = _parse_commit_rate_per_mbps_gst(d.pop("commitRatePerMbpsGst"))


        def _parse_commit_rate_per_mbps_inc_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        commit_rate_per_mbps_inc_gst = _parse_commit_rate_per_mbps_inc_gst(d.pop("commitRatePerMbpsIncGst"))


        def _parse_burst_rate_per_mbps_ex_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        burst_rate_per_mbps_ex_gst = _parse_burst_rate_per_mbps_ex_gst(d.pop("burstRatePerMbpsExGst"))


        def _parse_burst_rate_per_mbps_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        burst_rate_per_mbps_gst = _parse_burst_rate_per_mbps_gst(d.pop("burstRatePerMbpsGst"))


        def _parse_burst_rate_per_mbps_inc_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        burst_rate_per_mbps_inc_gst = _parse_burst_rate_per_mbps_inc_gst(d.pop("burstRatePerMbpsIncGst"))


        ports = []
        _ports = d.pop("ports")
        for ports_item_data in (_ports):
            ports_item = TransitOfferingPortsItem.from_dict(ports_item_data)



            ports.append(ports_item)


        transit_offering = cls(
            id=id,
            name=name,
            handoff=handoff,
            facility=facility,
            capacity_mbps=capacity_mbps,
            bursts=bursts,
            term_months=term_months,
            currency=currency,
            priced=priced,
            commit_rate_per_mbps_ex_gst=commit_rate_per_mbps_ex_gst,
            commit_rate_per_mbps_gst=commit_rate_per_mbps_gst,
            commit_rate_per_mbps_inc_gst=commit_rate_per_mbps_inc_gst,
            burst_rate_per_mbps_ex_gst=burst_rate_per_mbps_ex_gst,
            burst_rate_per_mbps_gst=burst_rate_per_mbps_gst,
            burst_rate_per_mbps_inc_gst=burst_rate_per_mbps_inc_gst,
            ports=ports,
        )


        transit_offering.additional_properties = d
        return transit_offering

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
