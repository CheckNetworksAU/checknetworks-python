from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.change_transit_service_body_burst_policy import ChangeTransitServiceBodyBurstPolicy
from ..models.change_transit_service_body_burst_policy import check_change_transit_service_body_burst_policy
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ChangeTransitServiceBody")



@_attrs_define
class ChangeTransitServiceBody:
    """ 
        Attributes:
            commit_mbps (int): The committed rate to end on, in Mbps. At least the service's own. Example: 1000.
            burst_policy (ChangeTransitServiceBodyBurstPolicy | Unset): `burst_95th` switches burst on. Left out, the
                service's own.
            burst_limit_mbps (int | None | Unset): The burst limit to end on, in Mbps, between the commit and the port's
                speed. Left out, the service's own, or on a service that did not burst our default for the commit.
            port_speed_mbps (int | None | Unset): The port. Only the service's own is accepted; a port change is made by our
                support team.
            dry_run (bool | Unset): True answers the quote and changes nothing. Default: False.
     """

    commit_mbps: int
    burst_policy: ChangeTransitServiceBodyBurstPolicy | Unset = UNSET
    burst_limit_mbps: int | None | Unset = UNSET
    port_speed_mbps: int | None | Unset = UNSET
    dry_run: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        commit_mbps = self.commit_mbps

        burst_policy: str | Unset = UNSET
        if not isinstance(self.burst_policy, Unset):
            burst_policy = self.burst_policy


        burst_limit_mbps: int | None | Unset
        if isinstance(self.burst_limit_mbps, Unset):
            burst_limit_mbps = UNSET
        else:
            burst_limit_mbps = self.burst_limit_mbps

        port_speed_mbps: int | None | Unset
        if isinstance(self.port_speed_mbps, Unset):
            port_speed_mbps = UNSET
        else:
            port_speed_mbps = self.port_speed_mbps

        dry_run = self.dry_run


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "commitMbps": commit_mbps,
        })
        if burst_policy is not UNSET:
            field_dict["burstPolicy"] = burst_policy
        if burst_limit_mbps is not UNSET:
            field_dict["burstLimitMbps"] = burst_limit_mbps
        if port_speed_mbps is not UNSET:
            field_dict["portSpeedMbps"] = port_speed_mbps
        if dry_run is not UNSET:
            field_dict["dryRun"] = dry_run

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        commit_mbps = d.pop("commitMbps")

        _burst_policy = d.pop("burstPolicy", UNSET)
        burst_policy: ChangeTransitServiceBodyBurstPolicy | Unset
        if isinstance(_burst_policy,  Unset):
            burst_policy = UNSET
        else:
            burst_policy = check_change_transit_service_body_burst_policy(_burst_policy)




        def _parse_burst_limit_mbps(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        burst_limit_mbps = _parse_burst_limit_mbps(d.pop("burstLimitMbps", UNSET))


        def _parse_port_speed_mbps(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        port_speed_mbps = _parse_port_speed_mbps(d.pop("portSpeedMbps", UNSET))


        dry_run = d.pop("dryRun", UNSET)

        change_transit_service_body = cls(
            commit_mbps=commit_mbps,
            burst_policy=burst_policy,
            burst_limit_mbps=burst_limit_mbps,
            port_speed_mbps=port_speed_mbps,
            dry_run=dry_run,
        )


        change_transit_service_body.additional_properties = d
        return change_transit_service_body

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
