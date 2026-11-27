from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.product_related_order_status import check_product_related_order_status
from ..models.product_related_order_status import ProductRelatedOrderStatus
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="ProductRelatedOrder")



@_attrs_define
class ProductRelatedOrder:
    """ 
        Attributes:
            id (str | Unset): The nbn reference of the Related Order, or a Check Networks PND while the status is
                PendingReview.
            status (ProductRelatedOrderStatus | Unset): The status of the Related Order. PendingReview: nbn could not accept
                the order as Check Networks sent it, and Check Networks will correct and resubmit it, as on the Product Order.
                Example: Acknowledged.
            sub_status (str | Unset): The substatus of the Related Order
            request_date_time (datetime.datetime | Unset): When the Related Order was created
     """

    id: str | Unset = UNSET
    status: ProductRelatedOrderStatus | Unset = UNSET
    sub_status: str | Unset = UNSET
    request_date_time: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        sub_status = self.sub_status

        request_date_time: str | Unset = UNSET
        if not isinstance(self.request_date_time, Unset):
            request_date_time = self.request_date_time.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if status is not UNSET:
            field_dict["status"] = status
        if sub_status is not UNSET:
            field_dict["subStatus"] = sub_status
        if request_date_time is not UNSET:
            field_dict["requestDateTime"] = request_date_time

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _status = d.pop("status", UNSET)
        status: ProductRelatedOrderStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_product_related_order_status(_status)




        sub_status = d.pop("subStatus", UNSET)

        _request_date_time = d.pop("requestDateTime", UNSET)
        request_date_time: datetime.datetime | Unset
        if isinstance(_request_date_time,  Unset):
            request_date_time = UNSET
        else:
            request_date_time = datetime.datetime.fromisoformat(_request_date_time)




        product_related_order = cls(
            id=id,
            status=status,
            sub_status=sub_status,
            request_date_time=request_date_time,
        )


        product_related_order.additional_properties = d
        return product_related_order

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
