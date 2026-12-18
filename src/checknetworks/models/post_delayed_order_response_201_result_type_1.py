from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_delayed_order_response_201_result_type_1_status import check_post_delayed_order_response_201_result_type_1_status
from ..models.post_delayed_order_response_201_result_type_1_status import PostDelayedOrderResponse201ResultType1Status
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="PostDelayedOrderResponse201ResultType1")



@_attrs_define
class PostDelayedOrderResponse201ResultType1:
    """ Made with its appointment, not held. It waits for its provisioning request (`AwaitingProvisioningRequest`), and is
    placed with nbn when that is sent (`Submitted`).

        Attributes:
            id (str): The Check Networks Delayed Order Reference #, by which it is cancelled.
            status (PostDelayedOrderResponse201ResultType1Status):
            appointment_id (str): The appointment the order was placed with.
            submit_date_time (datetime.datetime | Unset): When the order was placed with nbn.
            order_id (None | str | Unset): The nbn order ID.
     """

    id: str
    status: PostDelayedOrderResponse201ResultType1Status
    appointment_id: str
    submit_date_time: datetime.datetime | Unset = UNSET
    order_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status: str = self.status

        appointment_id = self.appointment_id

        submit_date_time: str | Unset = UNSET
        if not isinstance(self.submit_date_time, Unset):
            submit_date_time = self.submit_date_time.isoformat()

        order_id: None | str | Unset
        if isinstance(self.order_id, Unset):
            order_id = UNSET
        else:
            order_id = self.order_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "status": status,
            "appointmentId": appointment_id,
        })
        if submit_date_time is not UNSET:
            field_dict["submitDateTime"] = submit_date_time
        if order_id is not UNSET:
            field_dict["orderId"] = order_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        status = check_post_delayed_order_response_201_result_type_1_status(d.pop("status"))




        appointment_id = d.pop("appointmentId")

        _submit_date_time = d.pop("submitDateTime", UNSET)
        submit_date_time: datetime.datetime | Unset
        if isinstance(_submit_date_time,  Unset):
            submit_date_time = UNSET
        else:
            submit_date_time = datetime.datetime.fromisoformat(_submit_date_time)




        def _parse_order_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_id = _parse_order_id(d.pop("orderId", UNSET))


        post_delayed_order_response_201_result_type_1 = cls(
            id=id,
            status=status,
            appointment_id=appointment_id,
            submit_date_time=submit_date_time,
            order_id=order_id,
        )


        post_delayed_order_response_201_result_type_1.additional_properties = d
        return post_delayed_order_response_201_result_type_1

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
