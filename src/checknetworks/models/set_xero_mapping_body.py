from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.set_xero_mapping_body_charges import SetXeroMappingBodyCharges
  from ..models.set_xero_mapping_body_payments import SetXeroMappingBodyPayments
  from ..models.set_xero_mapping_body_products import SetXeroMappingBodyProducts
  from ..models.set_xero_mapping_body_tax import SetXeroMappingBodyTax





T = TypeVar("T", bound="SetXeroMappingBody")



@_attrs_define
class SetXeroMappingBody:
    """ 
        Attributes:
            revenue_default (None | str | Unset):  Example: 200.
            products (SetXeroMappingBodyProducts | Unset): A sales account by product ID.
            charges (SetXeroMappingBodyCharges | Unset): A sales account by your own charge's ID.
            payment_default (None | str | Unset):  Example: 090.
            payments (SetXeroMappingBodyPayments | Unset): A clearing account by gateway (`manual`, `stripe`, `square`,
                `gocardless`).
            tax (SetXeroMappingBodyTax | Unset):
            push_payments (bool | Unset): Send payments you record to Xero too.
     """

    revenue_default: None | str | Unset = UNSET
    products: SetXeroMappingBodyProducts | Unset = UNSET
    charges: SetXeroMappingBodyCharges | Unset = UNSET
    payment_default: None | str | Unset = UNSET
    payments: SetXeroMappingBodyPayments | Unset = UNSET
    tax: SetXeroMappingBodyTax | Unset = UNSET
    push_payments: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.set_xero_mapping_body_charges import SetXeroMappingBodyCharges # noqa: PLC0415
        from ..models.set_xero_mapping_body_payments import SetXeroMappingBodyPayments # noqa: PLC0415
        from ..models.set_xero_mapping_body_products import SetXeroMappingBodyProducts # noqa: PLC0415
        from ..models.set_xero_mapping_body_tax import SetXeroMappingBodyTax # noqa: PLC0415
        revenue_default: None | str | Unset
        if isinstance(self.revenue_default, Unset):
            revenue_default = UNSET
        else:
            revenue_default = self.revenue_default

        products: dict[str, Any] | Unset = UNSET
        if not isinstance(self.products, Unset):
            products = self.products.to_dict()

        charges: dict[str, Any] | Unset = UNSET
        if not isinstance(self.charges, Unset):
            charges = self.charges.to_dict()

        payment_default: None | str | Unset
        if isinstance(self.payment_default, Unset):
            payment_default = UNSET
        else:
            payment_default = self.payment_default

        payments: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payments, Unset):
            payments = self.payments.to_dict()

        tax: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tax, Unset):
            tax = self.tax.to_dict()

        push_payments = self.push_payments


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if revenue_default is not UNSET:
            field_dict["revenueDefault"] = revenue_default
        if products is not UNSET:
            field_dict["products"] = products
        if charges is not UNSET:
            field_dict["charges"] = charges
        if payment_default is not UNSET:
            field_dict["paymentDefault"] = payment_default
        if payments is not UNSET:
            field_dict["payments"] = payments
        if tax is not UNSET:
            field_dict["tax"] = tax
        if push_payments is not UNSET:
            field_dict["pushPayments"] = push_payments

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.set_xero_mapping_body_charges import SetXeroMappingBodyCharges # noqa: PLC0415
        from ..models.set_xero_mapping_body_payments import SetXeroMappingBodyPayments # noqa: PLC0415
        from ..models.set_xero_mapping_body_products import SetXeroMappingBodyProducts # noqa: PLC0415
        from ..models.set_xero_mapping_body_tax import SetXeroMappingBodyTax # noqa: PLC0415
        d = dict(src_dict)
        def _parse_revenue_default(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        revenue_default = _parse_revenue_default(d.pop("revenueDefault", UNSET))


        _products = d.pop("products", UNSET)
        products: SetXeroMappingBodyProducts | Unset
        if isinstance(_products,  Unset):
            products = UNSET
        else:
            products = SetXeroMappingBodyProducts.from_dict(_products)




        _charges = d.pop("charges", UNSET)
        charges: SetXeroMappingBodyCharges | Unset
        if isinstance(_charges,  Unset):
            charges = UNSET
        else:
            charges = SetXeroMappingBodyCharges.from_dict(_charges)




        def _parse_payment_default(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_default = _parse_payment_default(d.pop("paymentDefault", UNSET))


        _payments = d.pop("payments", UNSET)
        payments: SetXeroMappingBodyPayments | Unset
        if isinstance(_payments,  Unset):
            payments = UNSET
        else:
            payments = SetXeroMappingBodyPayments.from_dict(_payments)




        _tax = d.pop("tax", UNSET)
        tax: SetXeroMappingBodyTax | Unset
        if isinstance(_tax,  Unset):
            tax = UNSET
        else:
            tax = SetXeroMappingBodyTax.from_dict(_tax)




        push_payments = d.pop("pushPayments", UNSET)

        set_xero_mapping_body = cls(
            revenue_default=revenue_default,
            products=products,
            charges=charges,
            payment_default=payment_default,
            payments=payments,
            tax=tax,
            push_payments=push_payments,
        )


        set_xero_mapping_body.additional_properties = d
        return set_xero_mapping_body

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
