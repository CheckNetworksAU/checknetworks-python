from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_retail_price_book_response_200_result_markups_by_type import GetRetailPriceBookResponse200ResultMarkupsByType
  from ..models.retail_price_book_item import RetailPriceBookItem





T = TypeVar("T", bound="GetRetailPriceBookResponse200Result")



@_attrs_define
class GetRetailPriceBookResponse200Result:
    """ 
        Attributes:
            default_markup_pct (None | str): Your default markup, a percentage of what we charge you.
                Null when none is set. Example: 30.00.
            currency (str):  Example: AUD.
            items (list[RetailPriceBookItem]):
            markups_by_type (GetRetailPriceBookResponse200ResultMarkupsByType | Unset): Your markups by product type
                (service category), each a
                percentage of what we charge you. A type not listed uses
                the default markup. Empty when none is set. Example: {'hosted_pbx': '40.00'}.
     """

    default_markup_pct: None | str
    currency: str
    items: list[RetailPriceBookItem]
    markups_by_type: GetRetailPriceBookResponse200ResultMarkupsByType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_retail_price_book_response_200_result_markups_by_type import GetRetailPriceBookResponse200ResultMarkupsByType # noqa: PLC0415
        from ..models.retail_price_book_item import RetailPriceBookItem # noqa: PLC0415
        default_markup_pct: None | str
        default_markup_pct = self.default_markup_pct

        currency = self.currency

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)



        markups_by_type: dict[str, Any] | Unset = UNSET
        if not isinstance(self.markups_by_type, Unset):
            markups_by_type = self.markups_by_type.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "defaultMarkupPct": default_markup_pct,
            "currency": currency,
            "items": items,
        })
        if markups_by_type is not UNSET:
            field_dict["markupsByType"] = markups_by_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_retail_price_book_response_200_result_markups_by_type import GetRetailPriceBookResponse200ResultMarkupsByType # noqa: PLC0415
        from ..models.retail_price_book_item import RetailPriceBookItem # noqa: PLC0415
        d = dict(src_dict)
        def _parse_default_markup_pct(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        default_markup_pct = _parse_default_markup_pct(d.pop("defaultMarkupPct"))


        currency = d.pop("currency")

        items = []
        _items = d.pop("items")
        for items_item_data in (_items):
            items_item = RetailPriceBookItem.from_dict(items_item_data)



            items.append(items_item)


        _markups_by_type = d.pop("markupsByType", UNSET)
        markups_by_type: GetRetailPriceBookResponse200ResultMarkupsByType | Unset
        if isinstance(_markups_by_type,  Unset):
            markups_by_type = UNSET
        else:
            markups_by_type = GetRetailPriceBookResponse200ResultMarkupsByType.from_dict(_markups_by_type)




        get_retail_price_book_response_200_result = cls(
            default_markup_pct=default_markup_pct,
            currency=currency,
            items=items,
            markups_by_type=markups_by_type,
        )


        get_retail_price_book_response_200_result.additional_properties = d
        return get_retail_price_book_response_200_result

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
