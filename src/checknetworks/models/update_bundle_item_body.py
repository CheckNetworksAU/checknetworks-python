from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="UpdateBundleItemBody")



@_attrs_define
class UpdateBundleItemBody:
    """ 
        Attributes:
            position (int | Unset):
            waits_for_previous (bool | Unset):
            accept_new_price (bool | Unset): `true` to accept a draft data order's new, higher price
                (`checkoutBlockedReason` `price_changed`), so it can be checked out.
     """

    position: int | Unset = UNSET
    waits_for_previous: bool | Unset = UNSET
    accept_new_price: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        position = self.position

        waits_for_previous = self.waits_for_previous

        accept_new_price = self.accept_new_price


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if position is not UNSET:
            field_dict["position"] = position
        if waits_for_previous is not UNSET:
            field_dict["waitsForPrevious"] = waits_for_previous
        if accept_new_price is not UNSET:
            field_dict["acceptNewPrice"] = accept_new_price

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        position = d.pop("position", UNSET)

        waits_for_previous = d.pop("waitsForPrevious", UNSET)

        accept_new_price = d.pop("acceptNewPrice", UNSET)

        update_bundle_item_body = cls(
            position=position,
            waits_for_previous=waits_for_previous,
            accept_new_price=accept_new_price,
        )


        update_bundle_item_body.additional_properties = d
        return update_bundle_item_body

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
