from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.sip_trunk_pending_plan_change_type_0_direction import check_sip_trunk_pending_plan_change_type_0_direction
from ..models.sip_trunk_pending_plan_change_type_0_direction import SipTrunkPendingPlanChangeType0Direction
from ..models.sip_trunk_pending_plan_change_type_0_type import check_sip_trunk_pending_plan_change_type_0_type
from ..models.sip_trunk_pending_plan_change_type_0_type import SipTrunkPendingPlanChangeType0Type
from typing import cast
import datetime






T = TypeVar("T", bound="SipTrunkPendingPlanChangeType0")



@_attrs_define
class SipTrunkPendingPlanChangeType0:
    """ A plan or channel change booked for the next billing cycle, or null. A downgrade made with `PATCH
    /trunks/{username}` is booked this way; `DELETE /trunks/{username}/plan-change` cancels it.

        Attributes:
            direction (SipTrunkPendingPlanChangeType0Direction): Which way the change moves the trunk from its current plan
                and channels.
            type_ (SipTrunkPendingPlanChangeType0Type): The plan the trunk moves to.
            channels (int): The channels billed after the change; 0 on `payg`.
            effective_on (datetime.date): The date the change takes effect, the start of the next billing cycle.
     """

    direction: SipTrunkPendingPlanChangeType0Direction
    type_: SipTrunkPendingPlanChangeType0Type
    channels: int
    effective_on: datetime.date
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        direction: str = self.direction

        type_: str = self.type_

        channels = self.channels

        effective_on = self.effective_on.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "direction": direction,
            "type": type_,
            "channels": channels,
            "effectiveOn": effective_on,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        direction = check_sip_trunk_pending_plan_change_type_0_direction(d.pop("direction"))




        type_ = check_sip_trunk_pending_plan_change_type_0_type(d.pop("type"))




        channels = d.pop("channels")

        effective_on = datetime.date.fromisoformat(d.pop("effectiveOn"))




        sip_trunk_pending_plan_change_type_0 = cls(
            direction=direction,
            type_=type_,
            channels=channels,
            effective_on=effective_on,
        )


        sip_trunk_pending_plan_change_type_0.additional_properties = d
        return sip_trunk_pending_plan_change_type_0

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
