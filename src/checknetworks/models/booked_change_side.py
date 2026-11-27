from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.booked_change_side_plan_type_1 import BookedChangeSidePlanType1
from ..models.booked_change_side_plan_type_1 import check_booked_change_side_plan_type_1
from ..models.booked_change_side_plan_type_2_type_1 import BookedChangeSidePlanType2Type1
from ..models.booked_change_side_plan_type_2_type_1 import check_booked_change_side_plan_type_2_type_1
from ..models.booked_change_side_plan_type_3_type_1 import BookedChangeSidePlanType3Type1
from ..models.booked_change_side_plan_type_3_type_1 import check_booked_change_side_plan_type_3_type_1
from typing import cast






T = TypeVar("T", bound="BookedChangeSide")



@_attrs_define
class BookedChangeSide:
    """ One side of a booked change. A disconnect moves `status` (from the service's status now to `Cancelled`); a plan
    change moves `plan` and `channels`.

        Attributes:
            status (None | str): The data service's status, as `GET /data/services` names it; null on a plan change.
                Example: Live.
            plan (BookedChangeSidePlanType1 | BookedChangeSidePlanType2Type1 | BookedChangeSidePlanType3Type1 | None): The
                trunk's plan; null on a disconnect.
            channels (int | None): The channels billed on the trunk, 0 on `payg`; null on a disconnect.
     """

    status: None | str
    plan: BookedChangeSidePlanType1 | BookedChangeSidePlanType2Type1 | BookedChangeSidePlanType3Type1 | None
    channels: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status: None | str
        status = self.status

        plan: None | str
        if isinstance(self.plan, str):
            plan = self.plan
        elif isinstance(self.plan, str):
            plan = self.plan
        elif isinstance(self.plan, str):
            plan = self.plan
        else:
            plan = self.plan

        channels: int | None
        channels = self.channels


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
            "plan": plan,
            "channels": channels,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))


        def _parse_plan(data: object) -> BookedChangeSidePlanType1 | BookedChangeSidePlanType2Type1 | BookedChangeSidePlanType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                plan_type_1 = check_booked_change_side_plan_type_1(data)



                return plan_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                plan_type_2_type_1 = check_booked_change_side_plan_type_2_type_1(data)



                return plan_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                plan_type_3_type_1 = check_booked_change_side_plan_type_3_type_1(data)



                return plan_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BookedChangeSidePlanType1 | BookedChangeSidePlanType2Type1 | BookedChangeSidePlanType3Type1 | None, data)

        plan = _parse_plan(d.pop("plan"))


        def _parse_channels(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        channels = _parse_channels(d.pop("channels"))


        booked_change_side = cls(
            status=status,
            plan=plan,
            channels=channels,
        )


        booked_change_side.additional_properties = d
        return booked_change_side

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
