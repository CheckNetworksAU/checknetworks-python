from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.retail_price_sourced import RetailPriceSourced





T = TypeVar("T", bound="EndUserServiceBilling")



@_attrs_define
class EndUserServiceBilling:
    """ How one service you have given an end user bills. Its own price and setup
    fee, when set, win over your price book. Null means the book applies.
    Prices are ex-GST. We work out the GST under your tax settings.

        Attributes:
            assignment_id (UUID): The service's public id. Example: 4b8e2d17-6c3f-4a90-9d5e-1f7a3c6b2e08.
            product (None | str):  Example: SIP Trunk.
            sku (None | str):  Example: SIP_TRUNK.
            plan_id (None | UUID): The call plan pinned to this service, by its public id. It is one of your own. Null uses
                the product's default plan. Example: 1d6f3b84-7e2a-4c91-a5d0-6b9e2f4c8a17.
            price_ex_gst (None | str): This service's own price each period, ex-GST. Null when the price book applies.
                Example: 45.00.
            price_gst (None | str):  Example: 4.50.
            price_inc_gst (None | str):  Example: 49.50.
            setup_fee_ex_gst (None | str): This service's own setup fee, ex-GST. Null when the price book applies. "0.00" is
                free.
            setup_fee_gst (None | str):
            setup_fee_inc_gst (None | str):
            not_billed (bool): True when the whole service, with its fees and its usage, is left off
                the end user's invoices. Our invoice to you does not change.
            ends_on (datetime.date | None): The last day the service is billed to the end user, once ended.
            currency (str):  Example: AUD.
            bills_at (RetailPriceSourced): The price that will bill today, ex-GST with its GST, and where it comes
                from. `service_price` is this service's own price. `retail_book` is your
                price book. `default_markup` is your markup on what we charge you.
                `unpriced` means nothing prices it. It bills nothing and holds the end
                user's invoice for you to approve.
            setup_bills_at (RetailPriceSourced): The price that will bill today, ex-GST with its GST, and where it comes
                from. `service_price` is this service's own price. `retail_book` is your
                price book. `default_markup` is your markup on what we charge you.
                `unpriced` means nothing prices it. It bills nothing and holds the end
                user's invoice for you to approve.
     """

    assignment_id: UUID
    product: None | str
    sku: None | str
    plan_id: None | UUID
    price_ex_gst: None | str
    price_gst: None | str
    price_inc_gst: None | str
    setup_fee_ex_gst: None | str
    setup_fee_gst: None | str
    setup_fee_inc_gst: None | str
    not_billed: bool
    ends_on: datetime.date | None
    currency: str
    bills_at: RetailPriceSourced
    setup_bills_at: RetailPriceSourced
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.retail_price_sourced import RetailPriceSourced # noqa: PLC0415
        assignment_id = str(self.assignment_id)

        product: None | str
        product = self.product

        sku: None | str
        sku = self.sku

        plan_id: None | str
        if isinstance(self.plan_id, UUID):
            plan_id = str(self.plan_id)
        else:
            plan_id = self.plan_id

        price_ex_gst: None | str
        price_ex_gst = self.price_ex_gst

        price_gst: None | str
        price_gst = self.price_gst

        price_inc_gst: None | str
        price_inc_gst = self.price_inc_gst

        setup_fee_ex_gst: None | str
        setup_fee_ex_gst = self.setup_fee_ex_gst

        setup_fee_gst: None | str
        setup_fee_gst = self.setup_fee_gst

        setup_fee_inc_gst: None | str
        setup_fee_inc_gst = self.setup_fee_inc_gst

        not_billed = self.not_billed

        ends_on: None | str
        if isinstance(self.ends_on, datetime.date):
            ends_on = self.ends_on.isoformat()
        else:
            ends_on = self.ends_on

        currency = self.currency

        bills_at = self.bills_at.to_dict()

        setup_bills_at = self.setup_bills_at.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "assignmentId": assignment_id,
            "product": product,
            "sku": sku,
            "planId": plan_id,
            "priceExGst": price_ex_gst,
            "priceGst": price_gst,
            "priceIncGst": price_inc_gst,
            "setupFeeExGst": setup_fee_ex_gst,
            "setupFeeGst": setup_fee_gst,
            "setupFeeIncGst": setup_fee_inc_gst,
            "notBilled": not_billed,
            "endsOn": ends_on,
            "currency": currency,
            "billsAt": bills_at,
            "setupBillsAt": setup_bills_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.retail_price_sourced import RetailPriceSourced # noqa: PLC0415
        d = dict(src_dict)
        assignment_id = UUID(d.pop("assignmentId"))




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


        def _parse_price_ex_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        price_ex_gst = _parse_price_ex_gst(d.pop("priceExGst"))


        def _parse_price_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        price_gst = _parse_price_gst(d.pop("priceGst"))


        def _parse_price_inc_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        price_inc_gst = _parse_price_inc_gst(d.pop("priceIncGst"))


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


        not_billed = d.pop("notBilled")

        def _parse_ends_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ends_on_type_0 = datetime.date.fromisoformat(data)



                return ends_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        ends_on = _parse_ends_on(d.pop("endsOn"))


        currency = d.pop("currency")

        bills_at = RetailPriceSourced.from_dict(d.pop("billsAt"))




        setup_bills_at = RetailPriceSourced.from_dict(d.pop("setupBillsAt"))




        end_user_service_billing = cls(
            assignment_id=assignment_id,
            product=product,
            sku=sku,
            plan_id=plan_id,
            price_ex_gst=price_ex_gst,
            price_gst=price_gst,
            price_inc_gst=price_inc_gst,
            setup_fee_ex_gst=setup_fee_ex_gst,
            setup_fee_gst=setup_fee_gst,
            setup_fee_inc_gst=setup_fee_inc_gst,
            not_billed=not_billed,
            ends_on=ends_on,
            currency=currency,
            bills_at=bills_at,
            setup_bills_at=setup_bills_at,
        )


        end_user_service_billing.additional_properties = d
        return end_user_service_billing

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
