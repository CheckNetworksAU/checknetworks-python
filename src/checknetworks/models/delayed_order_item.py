from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.delayed_order_item_status import check_delayed_order_item_status
from ..models.delayed_order_item_status import DelayedOrderItemStatus
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="DelayedOrderItem")



@_attrs_define
class DelayedOrderItem:
    """ 
        Attributes:
            id (str | Unset): The Check Networks Delayed Order Reference #.
            carrier (str | Unset): The network the order will be placed on when it submits. Example: opticomm.
            status (DelayedOrderItemStatus | Unset): The status of the Delayed Order. Example: Delayed.
            submit_date_time (datetime.datetime | None | Unset): When this Delayed Order submits. Null while it is held for
                you. That means it was not sent at its time and needs you (see `heldForAction` on `order.delayed`). Submit it
                now, give it a new time, or cancel it.
     """

    id: str | Unset = UNSET
    carrier: str | Unset = UNSET
    status: DelayedOrderItemStatus | Unset = UNSET
    submit_date_time: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        carrier = self.carrier

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        submit_date_time: None | str | Unset
        if isinstance(self.submit_date_time, Unset):
            submit_date_time = UNSET
        elif isinstance(self.submit_date_time, datetime.datetime):
            submit_date_time = self.submit_date_time.isoformat()
        else:
            submit_date_time = self.submit_date_time


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if carrier is not UNSET:
            field_dict["carrier"] = carrier
        if status is not UNSET:
            field_dict["status"] = status
        if submit_date_time is not UNSET:
            field_dict["submitDateTime"] = submit_date_time

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        carrier = d.pop("carrier", UNSET)

        _status = d.pop("status", UNSET)
        status: DelayedOrderItemStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_delayed_order_item_status(_status)




        def _parse_submit_date_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                submit_date_time_type_0 = datetime.datetime.fromisoformat(data)



                return submit_date_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        submit_date_time = _parse_submit_date_time(d.pop("submitDateTime", UNSET))


        delayed_order_item = cls(
            id=id,
            carrier=carrier,
            status=status,
            submit_date_time=submit_date_time,
        )


        delayed_order_item.additional_properties = d
        return delayed_order_item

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
