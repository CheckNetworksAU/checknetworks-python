from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.psa_mapping_charges import PsaMappingCharges
  from ..models.psa_mapping_items_item import PsaMappingItemsItem
  from ..models.psa_mapping_products import PsaMappingProducts





T = TypeVar("T", bound="PsaMapping")



@_attrs_define
class PsaMapping:
    """ Which item in your PSA each product and own charge is sent as.

        Attributes:
            default (None | str | Unset): The item for any line with no item of its own. With none, such a line fails its
                push. Example: I-MISC.
            products (PsaMappingProducts | Unset): An item by product ID.
            charges (PsaMappingCharges | Unset): An item by your own charge's ID.
            items (list[PsaMappingItemsItem] | Unset): The items in your PSA to choose from.
     """

    default: None | str | Unset = UNSET
    products: PsaMappingProducts | Unset = UNSET
    charges: PsaMappingCharges | Unset = UNSET
    items: list[PsaMappingItemsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.psa_mapping_charges import PsaMappingCharges # noqa: PLC0415
        from ..models.psa_mapping_items_item import PsaMappingItemsItem # noqa: PLC0415
        from ..models.psa_mapping_products import PsaMappingProducts # noqa: PLC0415
        default: None | str | Unset
        if isinstance(self.default, Unset):
            default = UNSET
        else:
            default = self.default

        products: dict[str, Any] | Unset = UNSET
        if not isinstance(self.products, Unset):
            products = self.products.to_dict()

        charges: dict[str, Any] | Unset = UNSET
        if not isinstance(self.charges, Unset):
            charges = self.charges.to_dict()

        items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.items, Unset):
            items = []
            for items_item_data in self.items:
                items_item = items_item_data.to_dict()
                items.append(items_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if default is not UNSET:
            field_dict["default"] = default
        if products is not UNSET:
            field_dict["products"] = products
        if charges is not UNSET:
            field_dict["charges"] = charges
        if items is not UNSET:
            field_dict["items"] = items

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.psa_mapping_charges import PsaMappingCharges # noqa: PLC0415
        from ..models.psa_mapping_items_item import PsaMappingItemsItem # noqa: PLC0415
        from ..models.psa_mapping_products import PsaMappingProducts # noqa: PLC0415
        d = dict(src_dict)
        def _parse_default(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default = _parse_default(d.pop("default", UNSET))


        _products = d.pop("products", UNSET)
        products: PsaMappingProducts | Unset
        if isinstance(_products,  Unset):
            products = UNSET
        else:
            products = PsaMappingProducts.from_dict(_products)




        _charges = d.pop("charges", UNSET)
        charges: PsaMappingCharges | Unset
        if isinstance(_charges,  Unset):
            charges = UNSET
        else:
            charges = PsaMappingCharges.from_dict(_charges)




        _items = d.pop("items", UNSET)
        items: list[PsaMappingItemsItem] | Unset = UNSET
        if _items is not UNSET:
            items = []
            for items_item_data in _items:
                items_item = PsaMappingItemsItem.from_dict(items_item_data)



                items.append(items_item)


        psa_mapping = cls(
            default=default,
            products=products,
            charges=charges,
            items=items,
        )


        psa_mapping.additional_properties = d
        return psa_mapping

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
