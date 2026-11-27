from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.bundle import Bundle
  from ..models.submit_bundle_response_202_result_orders_item import SubmitBundleResponse202ResultOrdersItem





T = TypeVar("T", bound="SubmitBundleResponse202Result")



@_attrs_define
class SubmitBundleResponse202Result:
    """ 
        Attributes:
            released (list[str]): The ids of the items sent now.
            waiting (list[str]): The ids of the items that follow once the items above them complete.
            orders (list[SubmitBundleResponse202ResultOrdersItem]): One answer for each draft data order the submit was for:
                those in `orders`, else every draft in the bundle.
            bundle (Bundle): A bundle of data orders, numbers and a voice trunk, ordered together in sequence. It matches
                the portal's Bundles page.
     """

    released: list[str]
    waiting: list[str]
    orders: list[SubmitBundleResponse202ResultOrdersItem]
    bundle: Bundle
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.bundle import Bundle # noqa: PLC0415
        from ..models.submit_bundle_response_202_result_orders_item import SubmitBundleResponse202ResultOrdersItem # noqa: PLC0415
        released = self.released



        waiting = self.waiting



        orders = []
        for orders_item_data in self.orders:
            orders_item = orders_item_data.to_dict()
            orders.append(orders_item)



        bundle = self.bundle.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "released": released,
            "waiting": waiting,
            "orders": orders,
            "bundle": bundle,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bundle import Bundle # noqa: PLC0415
        from ..models.submit_bundle_response_202_result_orders_item import SubmitBundleResponse202ResultOrdersItem # noqa: PLC0415
        d = dict(src_dict)
        released = cast(list[str], d.pop("released"))


        waiting = cast(list[str], d.pop("waiting"))


        orders = []
        _orders = d.pop("orders")
        for orders_item_data in (_orders):
            orders_item = SubmitBundleResponse202ResultOrdersItem.from_dict(orders_item_data)



            orders.append(orders_item)


        bundle = Bundle.from_dict(d.pop("bundle"))




        submit_bundle_response_202_result = cls(
            released=released,
            waiting=waiting,
            orders=orders,
            bundle=bundle,
        )


        submit_bundle_response_202_result.additional_properties = d
        return submit_bundle_response_202_result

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
