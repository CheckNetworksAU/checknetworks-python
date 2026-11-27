from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="RetailPriceBookItem")



@_attrs_define
class RetailPriceBookItem:
    """ One product in your retail price book: what your end users are charged for
    it. Prices are held ex-GST; the GST and the price with GST are worked out
    under your own tax settings and the product's GST treatment.

        Attributes:
            id (UUID): The price's public id, used to change or remove it. Example: 9c4e7b21-3a5f-4d18-b6e2-0f8a1c5d7e94.
            product_id (UUID): The product's public id. Example: 6f1c2a9e-4b7d-4e2a-9c1f-2d8b5e7a3c10.
            product (None | str): The product's name. Example: nbn 100/20 Home.
            sku (None | str):  Example: NBN-100-20.
            price_ex_gst (str): The price each period (a month, or a year for an annual product), ex-GST. Example: 79.00.
            price_gst (str):  Example: 7.90.
            price_inc_gst (str):  Example: 86.90.
            setup_fee_ex_gst (None | str): The setup fee, ex-GST. Null when none is set, so the setup fee falls
                back to your default markup on ours; "0.00" is a free connection. Example: 99.00.
            setup_fee_gst (None | str):  Example: 9.90.
            setup_fee_inc_gst (None | str):  Example: 108.90.
            currency (str):  Example: AUD.
            effective_from (datetime.date | None): The day the price applies from. Every end user on the product moves to it
                then. Example: 2026-12-01.
            plan_id (None | UUID): The product's default call plan, one of your own published plans. It
                prices calls for end users whose service has no plan of its own. Null
                for none.
     """

    id: UUID
    product_id: UUID
    product: None | str
    sku: None | str
    price_ex_gst: str
    price_gst: str
    price_inc_gst: str
    setup_fee_ex_gst: None | str
    setup_fee_gst: None | str
    setup_fee_inc_gst: None | str
    currency: str
    effective_from: datetime.date | None
    plan_id: None | UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        product_id = str(self.product_id)

        product: None | str
        product = self.product

        sku: None | str
        sku = self.sku

        price_ex_gst = self.price_ex_gst

        price_gst = self.price_gst

        price_inc_gst = self.price_inc_gst

        setup_fee_ex_gst: None | str
        setup_fee_ex_gst = self.setup_fee_ex_gst

        setup_fee_gst: None | str
        setup_fee_gst = self.setup_fee_gst

        setup_fee_inc_gst: None | str
        setup_fee_inc_gst = self.setup_fee_inc_gst

        currency = self.currency

        effective_from: None | str
        if isinstance(self.effective_from, datetime.date):
            effective_from = self.effective_from.isoformat()
        else:
            effective_from = self.effective_from

        plan_id: None | str
        if isinstance(self.plan_id, UUID):
            plan_id = str(self.plan_id)
        else:
            plan_id = self.plan_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "productId": product_id,
            "product": product,
            "sku": sku,
            "priceExGst": price_ex_gst,
            "priceGst": price_gst,
            "priceIncGst": price_inc_gst,
            "setupFeeExGst": setup_fee_ex_gst,
            "setupFeeGst": setup_fee_gst,
            "setupFeeIncGst": setup_fee_inc_gst,
            "currency": currency,
            "effectiveFrom": effective_from,
            "planId": plan_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        product_id = UUID(d.pop("productId"))




        def _parse_product(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        product = _parse_product(d.pop("product"))


        def _parse_sku(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        sku = _parse_sku(d.pop("sku"))


        price_ex_gst = d.pop("priceExGst")

        price_gst = d.pop("priceGst")

        price_inc_gst = d.pop("priceIncGst")

        def _parse_setup_fee_ex_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        setup_fee_ex_gst = _parse_setup_fee_ex_gst(d.pop("setupFeeExGst"))


        def _parse_setup_fee_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        setup_fee_gst = _parse_setup_fee_gst(d.pop("setupFeeGst"))


        def _parse_setup_fee_inc_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        setup_fee_inc_gst = _parse_setup_fee_inc_gst(d.pop("setupFeeIncGst"))


        currency = d.pop("currency")

        def _parse_effective_from(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                effective_from_type_0 = datetime.date.fromisoformat(data)



                return effective_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        effective_from = _parse_effective_from(d.pop("effectiveFrom"))


        def _parse_plan_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                plan_id_type_0 = UUID(data)



                return plan_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        plan_id = _parse_plan_id(d.pop("planId"))


        retail_price_book_item = cls(
            id=id,
            product_id=product_id,
            product=product,
            sku=sku,
            price_ex_gst=price_ex_gst,
            price_gst=price_gst,
            price_inc_gst=price_inc_gst,
            setup_fee_ex_gst=setup_fee_ex_gst,
            setup_fee_gst=setup_fee_gst,
            setup_fee_inc_gst=setup_fee_inc_gst,
            currency=currency,
            effective_from=effective_from,
            plan_id=plan_id,
        )


        retail_price_book_item.additional_properties = d
        return retail_price_book_item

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
