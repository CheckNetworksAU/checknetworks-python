from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.quote_price_price_type import check_quote_price_price_type
from ..models.quote_price_price_type import QuotePricePriceType
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.money import Money





T = TypeVar("T", bound="QuotePrice")



@_attrs_define
class QuotePrice:
    """ 
        Attributes:
            price_type (QuotePricePriceType | Unset): Indicates whether QuotePrice is recurring or non-recurring Example:
                oneOff.
            name (str | Unset): Product Name
            description (str | Unset): Identifier for Fibre Build Contribution
            recurring_charge_period (str | Unset): Period of the recurring charges Default: 'monthly'.
            price (Money | Unset):
     """

    price_type: QuotePricePriceType | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    recurring_charge_period: str | Unset = 'monthly'
    price: Money | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.money import Money # noqa: PLC0415
        price_type: str | Unset = UNSET
        if not isinstance(self.price_type, Unset):
            price_type = self.price_type


        name = self.name

        description = self.description

        recurring_charge_period = self.recurring_charge_period

        price: dict[str, Any] | Unset = UNSET
        if not isinstance(self.price, Unset):
            price = self.price.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if price_type is not UNSET:
            field_dict["priceType"] = price_type
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if recurring_charge_period is not UNSET:
            field_dict["recurringChargePeriod"] = recurring_charge_period
        if price is not UNSET:
            field_dict["price"] = price

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.money import Money # noqa: PLC0415
        d = dict(src_dict)
        _price_type = d.pop("priceType", UNSET)
        price_type: QuotePricePriceType | Unset
        if isinstance(_price_type,  Unset):
            price_type = UNSET
        else:
            price_type = check_quote_price_price_type(_price_type)




        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        recurring_charge_period = d.pop("recurringChargePeriod", UNSET)

        _price = d.pop("price", UNSET)
        price: Money | Unset
        if isinstance(_price,  Unset):
            price = UNSET
        else:
            price = Money.from_dict(_price)




        quote_price = cls(
            price_type=price_type,
            name=name,
            description=description,
            recurring_charge_period=recurring_charge_period,
            price=price,
        )


        quote_price.additional_properties = d
        return quote_price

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
