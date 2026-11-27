from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.number_offer_block_size import check_number_offer_block_size
from ..models.number_offer_block_size import NumberOfferBlockSize
from ..models.number_offer_source import check_number_offer_source
from ..models.number_offer_source import NumberOfferSource
from typing import cast






T = TypeVar("T", bound="NumberOffer")



@_attrs_define
class NumberOffer:
    """ A number, or the start of a block, you can order now, with its price per number. The price is the monthly price at
    the tier your holding of this type reaches with these numbers, as your invoice will charge it.

        Attributes:
            number (str): The number, or the first number of the block, as E.164 digits with no `+`. Example: 61755512340.
            last_number (str): The last number of the block; the same as `number` for a single number. Example: 61755512349.
            block_size (NumberOfferBlockSize):
            source (NumberOfferSource): `stock`: a number we hold. Hold a single one with `POST /numbers/holds` and order it
                with the `holdId`; order a block by its type, area and size, which takes this block. `supplier`: a number our
                supplier offers where we hold none; order it with `offerId`. Nothing is reserved with the supplier until you
                order.
            offer_id (None | str): For a `supplier` number, the reference to order it by; null for `stock`.
            monthly_price_ex_gst (None | str): The monthly price per number without GST, in dollars. Null when no price
                applies. Example: 2.50.
            monthly_price_gst (None | str):  Example: 0.25.
            monthly_price_inc_gst (None | str):  Example: 2.75.
            setup_price_ex_gst (None | str): The one-off setup fee per number without GST, in dollars. Null when none
                applies. Example: 0.00.
            setup_price_gst (None | str):  Example: 0.00.
            setup_price_inc_gst (None | str):  Example: 0.00.
            currency (str):  Example: AUD.
     """

    number: str
    last_number: str
    block_size: NumberOfferBlockSize
    source: NumberOfferSource
    offer_id: None | str
    monthly_price_ex_gst: None | str
    monthly_price_gst: None | str
    monthly_price_inc_gst: None | str
    setup_price_ex_gst: None | str
    setup_price_gst: None | str
    setup_price_inc_gst: None | str
    currency: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        number = self.number

        last_number = self.last_number

        block_size: int = self.block_size

        source: str = self.source

        offer_id: None | str
        offer_id = self.offer_id

        monthly_price_ex_gst: None | str
        monthly_price_ex_gst = self.monthly_price_ex_gst

        monthly_price_gst: None | str
        monthly_price_gst = self.monthly_price_gst

        monthly_price_inc_gst: None | str
        monthly_price_inc_gst = self.monthly_price_inc_gst

        setup_price_ex_gst: None | str
        setup_price_ex_gst = self.setup_price_ex_gst

        setup_price_gst: None | str
        setup_price_gst = self.setup_price_gst

        setup_price_inc_gst: None | str
        setup_price_inc_gst = self.setup_price_inc_gst

        currency = self.currency


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "number": number,
            "lastNumber": last_number,
            "blockSize": block_size,
            "source": source,
            "offerId": offer_id,
            "monthlyPriceExGst": monthly_price_ex_gst,
            "monthlyPriceGst": monthly_price_gst,
            "monthlyPriceIncGst": monthly_price_inc_gst,
            "setupPriceExGst": setup_price_ex_gst,
            "setupPriceGst": setup_price_gst,
            "setupPriceIncGst": setup_price_inc_gst,
            "currency": currency,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        number = d.pop("number")

        last_number = d.pop("lastNumber")

        block_size = check_number_offer_block_size(d.pop("blockSize"))




        source = check_number_offer_source(d.pop("source"))




        def _parse_offer_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        offer_id = _parse_offer_id(d.pop("offerId"))


        def _parse_monthly_price_ex_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        monthly_price_ex_gst = _parse_monthly_price_ex_gst(d.pop("monthlyPriceExGst"))


        def _parse_monthly_price_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        monthly_price_gst = _parse_monthly_price_gst(d.pop("monthlyPriceGst"))


        def _parse_monthly_price_inc_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        monthly_price_inc_gst = _parse_monthly_price_inc_gst(d.pop("monthlyPriceIncGst"))


        def _parse_setup_price_ex_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        setup_price_ex_gst = _parse_setup_price_ex_gst(d.pop("setupPriceExGst"))


        def _parse_setup_price_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        setup_price_gst = _parse_setup_price_gst(d.pop("setupPriceGst"))


        def _parse_setup_price_inc_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        setup_price_inc_gst = _parse_setup_price_inc_gst(d.pop("setupPriceIncGst"))


        currency = d.pop("currency")

        number_offer = cls(
            number=number,
            last_number=last_number,
            block_size=block_size,
            source=source,
            offer_id=offer_id,
            monthly_price_ex_gst=monthly_price_ex_gst,
            monthly_price_gst=monthly_price_gst,
            monthly_price_inc_gst=monthly_price_inc_gst,
            setup_price_ex_gst=setup_price_ex_gst,
            setup_price_gst=setup_price_gst,
            setup_price_inc_gst=setup_price_inc_gst,
            currency=currency,
        )


        number_offer.additional_properties = d
        return number_offer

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
