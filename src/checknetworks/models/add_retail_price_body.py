from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="AddRetailPriceBody")



@_attrs_define
class AddRetailPriceBody:
    """ 
        Attributes:
            product_id (UUID): The product's public id, as the unpriced queue and the price book return it. Example:
                6f1c2a9e-4b7d-4e2a-9c1f-2d8b5e7a3c10.
            price (float | str): The price each period, ex-GST, in dollars, up to two decimals. Example: 79.00.
            setup_fee (float | None | str | Unset): The setup fee, ex-GST, in dollars. Leave it out, or send null,
                for none set. 0 is a free connection. Example: 99.00.
            effective_from (datetime.date | None | Unset): The day the price applies from. It is today when you leave it out
                or send null. Example: 2026-12-01.
     """

    product_id: UUID
    price: float | str
    setup_fee: float | None | str | Unset = UNSET
    effective_from: datetime.date | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        product_id = str(self.product_id)

        price: float | str
        price = self.price

        setup_fee: float | None | str | Unset
        if isinstance(self.setup_fee, Unset):
            setup_fee = UNSET
        else:
            setup_fee = self.setup_fee

        effective_from: None | str | Unset
        if isinstance(self.effective_from, Unset):
            effective_from = UNSET
        elif isinstance(self.effective_from, datetime.date):
            effective_from = self.effective_from.isoformat()
        else:
            effective_from = self.effective_from


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "productId": product_id,
            "price": price,
        })
        if setup_fee is not UNSET:
            field_dict["setupFee"] = setup_fee
        if effective_from is not UNSET:
            field_dict["effectiveFrom"] = effective_from

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        product_id = UUID(d.pop("productId"))




        def _parse_price(data: object) -> float | str:
            return cast(float | str, data)

        price = _parse_price(d.pop("price"))


        def _parse_setup_fee(data: object) -> float | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | str | Unset, data)

        setup_fee = _parse_setup_fee(d.pop("setupFee", UNSET))


        def _parse_effective_from(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                effective_from_type_0 = datetime.date.fromisoformat(data)



                return effective_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        effective_from = _parse_effective_from(d.pop("effectiveFrom", UNSET))


        add_retail_price_body = cls(
            product_id=product_id,
            price=price,
            setup_fee=setup_fee,
            effective_from=effective_from,
        )


        add_retail_price_body.additional_properties = d
        return add_retail_price_body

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
