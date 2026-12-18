from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.transit_order_accepted_prefixes_type_0_accepted_item_rpki import check_transit_order_accepted_prefixes_type_0_accepted_item_rpki
from ..models.transit_order_accepted_prefixes_type_0_accepted_item_rpki import TransitOrderAcceptedPrefixesType0AcceptedItemRpki
from typing import cast






T = TypeVar("T", bound="TransitOrderAcceptedPrefixesType0AcceptedItem")



@_attrs_define
class TransitOrderAcceptedPrefixesType0AcceptedItem:
    """ 
        Attributes:
            prefix (str):  Example: 203.0.113.0/24.
            origin (int): The AS number the route is registered to originate from. Example: 64500.
            rpki (TransitOrderAcceptedPrefixesType0AcceptedItemRpki): The route's RPKI state. `not_found` means no ROA
                covers it, which we accept.
     """

    prefix: str
    origin: int
    rpki: TransitOrderAcceptedPrefixesType0AcceptedItemRpki
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        prefix = self.prefix

        origin = self.origin

        rpki: str = self.rpki


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "prefix": prefix,
            "origin": origin,
            "rpki": rpki,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        prefix = d.pop("prefix")

        origin = d.pop("origin")

        rpki = check_transit_order_accepted_prefixes_type_0_accepted_item_rpki(d.pop("rpki"))




        transit_order_accepted_prefixes_type_0_accepted_item = cls(
            prefix=prefix,
            origin=origin,
            rpki=rpki,
        )


        transit_order_accepted_prefixes_type_0_accepted_item.additional_properties = d
        return transit_order_accepted_prefixes_type_0_accepted_item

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
