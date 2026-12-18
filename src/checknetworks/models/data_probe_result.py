from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_probe_result_kind import check_data_probe_result_kind
from ..models.data_probe_result_kind import DataProbeResultKind
from typing import cast






T = TypeVar("T", bound="DataProbeResult")



@_attrs_define
class DataProbeResult:
    """ A ping or traceroute from our network to the service's own address, as our network ran it.

        Attributes:
            service (str): The service's product reference. Example: PRI000123456789.
            kind (DataProbeResultKind):  Example: ping.
            address (str): The address the service's session has now, which was tested. Example: 100.64.2.30.
            succeeded (bool): The command ended by itself with exit code 0. For a ping, every ping or some were answered;
                read `output` for the loss. Example: True.
            exit_code (int | None): The command's exit code. Null when it was stopped at the time limit. Example: 0.
            timed_out (bool): The command was stopped at the 20-second limit. `output` holds what it printed by then.
                Example: False.
            duration_ms (int): How long it ran, in milliseconds. Example: 4010.
            output (str): What the command printed, as our network saw it. Example: PING 100.64.2.30 (100.64.2.30) 56(84)
                bytes of data.
                64 bytes from 100.64.2.30: icmp_seq=1 ttl=64 time=0.412 ms

                --- 100.64.2.30 ping statistics ---
                5 packets transmitted, 5 received, 0% packet loss, time 4005ms
                .
     """

    service: str
    kind: DataProbeResultKind
    address: str
    succeeded: bool
    exit_code: int | None
    timed_out: bool
    duration_ms: int
    output: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        service = self.service

        kind: str = self.kind

        address = self.address

        succeeded = self.succeeded

        exit_code: int | None
        exit_code = self.exit_code

        timed_out = self.timed_out

        duration_ms = self.duration_ms

        output = self.output


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "service": service,
            "kind": kind,
            "address": address,
            "succeeded": succeeded,
            "exitCode": exit_code,
            "timedOut": timed_out,
            "durationMs": duration_ms,
            "output": output,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        service = d.pop("service")

        kind = check_data_probe_result_kind(d.pop("kind"))




        address = d.pop("address")

        succeeded = d.pop("succeeded")

        def _parse_exit_code(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        exit_code = _parse_exit_code(d.pop("exitCode"))


        timed_out = d.pop("timedOut")

        duration_ms = d.pop("durationMs")

        output = d.pop("output")

        data_probe_result = cls(
            service=service,
            kind=kind,
            address=address,
            succeeded=succeeded,
            exit_code=exit_code,
            timed_out=timed_out,
            duration_ms=duration_ms,
            output=output,
        )


        data_probe_result.additional_properties = d
        return data_probe_result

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
