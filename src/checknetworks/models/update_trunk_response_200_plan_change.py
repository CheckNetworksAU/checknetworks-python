from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_trunk_response_200_plan_change_direction import check_update_trunk_response_200_plan_change_direction
from ..models.update_trunk_response_200_plan_change_direction import UpdateTrunkResponse200PlanChangeDirection
from ..models.update_trunk_response_200_plan_change_type import check_update_trunk_response_200_plan_change_type
from ..models.update_trunk_response_200_plan_change_type import UpdateTrunkResponse200PlanChangeType
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="UpdateTrunkResponse200PlanChange")



@_attrs_define
class UpdateTrunkResponse200PlanChange:
    """ Present only when the request changed the trunk's plan or its billed channel count. Absent for an ordinary edit.

        Attributes:
            direction (UpdateTrunkResponse200PlanChangeDirection | Unset): Which way the change moves your entitlement.
            applied_immediately (bool | Unset): True for an upgrade, which is already live. False for a downgrade, which
                starts on `effectiveOn`.
            effective_on (datetime.date | Unset): The date the new plan applies from. It is today for an upgrade, and the
                first day of your next billing cycle for a downgrade.
            type_ (UpdateTrunkResponse200PlanChangeType | Unset): The plan the trunk moves to.
            channels (int | Unset): The billed channel count the trunk moves to (0 on `payg`).
     """

    direction: UpdateTrunkResponse200PlanChangeDirection | Unset = UNSET
    applied_immediately: bool | Unset = UNSET
    effective_on: datetime.date | Unset = UNSET
    type_: UpdateTrunkResponse200PlanChangeType | Unset = UNSET
    channels: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        direction: str | Unset = UNSET
        if not isinstance(self.direction, Unset):
            direction = self.direction


        applied_immediately = self.applied_immediately

        effective_on: str | Unset = UNSET
        if not isinstance(self.effective_on, Unset):
            effective_on = self.effective_on.isoformat()

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        channels = self.channels


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if direction is not UNSET:
            field_dict["direction"] = direction
        if applied_immediately is not UNSET:
            field_dict["appliedImmediately"] = applied_immediately
        if effective_on is not UNSET:
            field_dict["effectiveOn"] = effective_on
        if type_ is not UNSET:
            field_dict["type"] = type_
        if channels is not UNSET:
            field_dict["channels"] = channels

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _direction = d.pop("direction", UNSET)
        direction: UpdateTrunkResponse200PlanChangeDirection | Unset
        if isinstance(_direction,  Unset):
            direction = UNSET
        else:
            direction = check_update_trunk_response_200_plan_change_direction(_direction)




        applied_immediately = d.pop("appliedImmediately", UNSET)

        _effective_on = d.pop("effectiveOn", UNSET)
        effective_on: datetime.date | Unset
        if isinstance(_effective_on,  Unset):
            effective_on = UNSET
        else:
            effective_on = datetime.date.fromisoformat(_effective_on)




        _type_ = d.pop("type", UNSET)
        type_: UpdateTrunkResponse200PlanChangeType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_update_trunk_response_200_plan_change_type(_type_)




        channels = d.pop("channels", UNSET)

        update_trunk_response_200_plan_change = cls(
            direction=direction,
            applied_immediately=applied_immediately,
            effective_on=effective_on,
            type_=type_,
            channels=channels,
        )


        update_trunk_response_200_plan_change.additional_properties = d
        return update_trunk_response_200_plan_change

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
