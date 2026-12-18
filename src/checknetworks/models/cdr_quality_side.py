from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="CdrQualitySide")



@_attrs_define
class CdrQualitySide:
    """ One side's media quality on a call.

        Attributes:
            mos (float | None): The mean opinion score the side heard, from 1 (unusable) to 5 (excellent), averaged over the
                call. Example: 4.3.
            packet_loss_pct (float | None): The share of the side's audio packets lost, as a percentage. Example: 0.4.
            jitter_ms (int | None): The variation in packet arrival the side saw, in milliseconds. Example: 12.
     """

    mos: float | None
    packet_loss_pct: float | None
    jitter_ms: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        mos: float | None
        mos = self.mos

        packet_loss_pct: float | None
        packet_loss_pct = self.packet_loss_pct

        jitter_ms: int | None
        jitter_ms = self.jitter_ms


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "mos": mos,
            "packetLossPct": packet_loss_pct,
            "jitterMs": jitter_ms,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_mos(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        mos = _parse_mos(d.pop("mos"))


        def _parse_packet_loss_pct(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        packet_loss_pct = _parse_packet_loss_pct(d.pop("packetLossPct"))


        def _parse_jitter_ms(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        jitter_ms = _parse_jitter_ms(d.pop("jitterMs"))


        cdr_quality_side = cls(
            mos=mos,
            packet_loss_pct=packet_loss_pct,
            jitter_ms=jitter_ms,
        )


        cdr_quality_side.additional_properties = d
        return cdr_quality_side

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
