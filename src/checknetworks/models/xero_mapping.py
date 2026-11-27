from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.xero_mapping_charges import XeroMappingCharges
  from ..models.xero_mapping_choices import XeroMappingChoices
  from ..models.xero_mapping_payments import XeroMappingPayments
  from ..models.xero_mapping_products import XeroMappingProducts
  from ..models.xero_mapping_tax import XeroMappingTax





T = TypeVar("T", bound="XeroMapping")



@_attrs_define
class XeroMapping:
    """ Which of your Xero organisation's accounts and tax rates your end-user documents use. Every value is an account code
    or tax type from your own chart of accounts (`choices`). We assume nothing, so we send nothing until the mapping is
    complete.

        Attributes:
            products (XeroMappingProducts): A sales account for a product's lines, by product ID, in place of
                `revenueDefault`. Example: {'12': '220'}.
            charges (XeroMappingCharges): A sales account for one of your own charges, by charge ID, in place of
                `revenueDefault`.
            payments (XeroMappingPayments): A clearing account for each way an end user pays, which is `manual`, `stripe`,
                `square` or `gocardless`. It replaces `paymentDefault`. Example: {'stripe': '611'}.
            tax (XeroMappingTax): The Xero tax rate for GST lines (`taxed`), GST-free lines (`free`) and lines with no GST
                (`none`).
            push_payments (bool): Whether payments you record are sent to Xero too.
            choices (XeroMappingChoices): What your chart of accounts offers for each kind of mapping today.
            problems (list[str]): What still stops a push. Empty when ready.
            revenue_default (None | str | Unset): The sales account every invoice line goes to unless its product or charge
                has its own. Example: 200.
            payment_default (None | str | Unset): The account payments are received into, unless their gateway has its own.
                Needed only when `pushPayments` is on. Example: 090.
     """

    products: XeroMappingProducts
    charges: XeroMappingCharges
    payments: XeroMappingPayments
    tax: XeroMappingTax
    push_payments: bool
    choices: XeroMappingChoices
    problems: list[str]
    revenue_default: None | str | Unset = UNSET
    payment_default: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.xero_mapping_charges import XeroMappingCharges # noqa: PLC0415
        from ..models.xero_mapping_choices import XeroMappingChoices # noqa: PLC0415
        from ..models.xero_mapping_payments import XeroMappingPayments # noqa: PLC0415
        from ..models.xero_mapping_products import XeroMappingProducts # noqa: PLC0415
        from ..models.xero_mapping_tax import XeroMappingTax # noqa: PLC0415
        products = self.products.to_dict()

        charges = self.charges.to_dict()

        payments = self.payments.to_dict()

        tax = self.tax.to_dict()

        push_payments = self.push_payments

        choices = self.choices.to_dict()

        problems = self.problems



        revenue_default: None | str | Unset
        if isinstance(self.revenue_default, Unset):
            revenue_default = UNSET
        else:
            revenue_default = self.revenue_default

        payment_default: None | str | Unset
        if isinstance(self.payment_default, Unset):
            payment_default = UNSET
        else:
            payment_default = self.payment_default


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "products": products,
            "charges": charges,
            "payments": payments,
            "tax": tax,
            "pushPayments": push_payments,
            "choices": choices,
            "problems": problems,
        })
        if revenue_default is not UNSET:
            field_dict["revenueDefault"] = revenue_default
        if payment_default is not UNSET:
            field_dict["paymentDefault"] = payment_default

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.xero_mapping_charges import XeroMappingCharges # noqa: PLC0415
        from ..models.xero_mapping_choices import XeroMappingChoices # noqa: PLC0415
        from ..models.xero_mapping_payments import XeroMappingPayments # noqa: PLC0415
        from ..models.xero_mapping_products import XeroMappingProducts # noqa: PLC0415
        from ..models.xero_mapping_tax import XeroMappingTax # noqa: PLC0415
        d = dict(src_dict)
        products = XeroMappingProducts.from_dict(d.pop("products"))




        charges = XeroMappingCharges.from_dict(d.pop("charges"))




        payments = XeroMappingPayments.from_dict(d.pop("payments"))




        tax = XeroMappingTax.from_dict(d.pop("tax"))




        push_payments = d.pop("pushPayments")

        choices = XeroMappingChoices.from_dict(d.pop("choices"))




        problems = cast(list[str], d.pop("problems"))


        def _parse_revenue_default(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        revenue_default = _parse_revenue_default(d.pop("revenueDefault", UNSET))


        def _parse_payment_default(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_default = _parse_payment_default(d.pop("paymentDefault", UNSET))


        xero_mapping = cls(
            products=products,
            charges=charges,
            payments=payments,
            tax=tax,
            push_payments=push_payments,
            choices=choices,
            problems=problems,
            revenue_default=revenue_default,
            payment_default=payment_default,
        )


        xero_mapping.additional_properties = d
        return xero_mapping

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
