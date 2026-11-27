from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="PatchDataDelayedOrderRescheduleBody")



@_attrs_define
class PatchDataDelayedOrderRescheduleBody:
    """ 
        Attributes:
            submit_timestamp (datetime.datetime): The new time to submit to the carrier. Must be at least 15 minutes into
                the future and no more than 30 days into the future.
                Must be an ISO 8601 date-time with its UTC offset, for example `2026-12-01T09:00:00+11:00` or
                `2026-11-30T22:00:00Z`. A time without an offset is refused with a 422 naming the field.
     """

    submit_timestamp: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        submit_timestamp = self.submit_timestamp.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "submitTimestamp": submit_timestamp,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        submit_timestamp = datetime.datetime.fromisoformat(d.pop("submitTimestamp"))




        patch_data_delayed_order_reschedule_body = cls(
            submit_timestamp=submit_timestamp,
        )


        patch_data_delayed_order_reschedule_body.additional_properties = d
        return patch_data_delayed_order_reschedule_body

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
