from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.did_number_routing_item_failover_type_0_trigger import check_did_number_routing_item_failover_type_0_trigger
from ..models.did_number_routing_item_failover_type_0_trigger import DidNumberRoutingItemFailoverType0Trigger
from typing import cast






T = TypeVar("T", bound="DidNumberRoutingItemFailoverType0")



@_attrs_define
class DidNumberRoutingItemFailoverType0:
    """ When the call moves on to the next step. Null on the last step, and on a step that never fails over.

        Attributes:
            trigger (DidNumberRoutingItemFailoverType0Trigger): `afterSeconds`: after `seconds` of ringing unanswered.
                `whenUnreachable`: when the destination cannot be reached.
            seconds (int | None): For `afterSeconds`, one of 5, 10, 15, 30, 45, 60, 90, 120 or 180, or a value we already
                set on this chain. Null for `whenUnreachable`. Example: 30.
     """

    trigger: DidNumberRoutingItemFailoverType0Trigger
    seconds: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        trigger: str = self.trigger

        seconds: int | None
        seconds = self.seconds


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "trigger": trigger,
            "seconds": seconds,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        trigger = check_did_number_routing_item_failover_type_0_trigger(d.pop("trigger"))




        def _parse_seconds(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        seconds = _parse_seconds(d.pop("seconds"))


        did_number_routing_item_failover_type_0 = cls(
            trigger=trigger,
            seconds=seconds,
        )


        did_number_routing_item_failover_type_0.additional_properties = d
        return did_number_routing_item_failover_type_0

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
