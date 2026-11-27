from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.xero_choice import XeroChoice





T = TypeVar("T", bound="XeroMappingChoices")



@_attrs_define
class XeroMappingChoices:
    """ What your chart of accounts offers for each kind of mapping today.

        Attributes:
            revenue_accounts (list[XeroChoice] | Unset):
            payment_accounts (list[XeroChoice] | Unset):
            tax_rates (list[XeroChoice] | Unset):
            gateways (list[str] | Unset):  Example: ['manual', 'stripe', 'square', 'gocardless'].
     """

    revenue_accounts: list[XeroChoice] | Unset = UNSET
    payment_accounts: list[XeroChoice] | Unset = UNSET
    tax_rates: list[XeroChoice] | Unset = UNSET
    gateways: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.xero_choice import XeroChoice # noqa: PLC0415
        revenue_accounts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.revenue_accounts, Unset):
            revenue_accounts = []
            for revenue_accounts_item_data in self.revenue_accounts:
                revenue_accounts_item = revenue_accounts_item_data.to_dict()
                revenue_accounts.append(revenue_accounts_item)



        payment_accounts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.payment_accounts, Unset):
            payment_accounts = []
            for payment_accounts_item_data in self.payment_accounts:
                payment_accounts_item = payment_accounts_item_data.to_dict()
                payment_accounts.append(payment_accounts_item)



        tax_rates: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tax_rates, Unset):
            tax_rates = []
            for tax_rates_item_data in self.tax_rates:
                tax_rates_item = tax_rates_item_data.to_dict()
                tax_rates.append(tax_rates_item)



        gateways: list[str] | Unset = UNSET
        if not isinstance(self.gateways, Unset):
            gateways = self.gateways




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if revenue_accounts is not UNSET:
            field_dict["revenueAccounts"] = revenue_accounts
        if payment_accounts is not UNSET:
            field_dict["paymentAccounts"] = payment_accounts
        if tax_rates is not UNSET:
            field_dict["taxRates"] = tax_rates
        if gateways is not UNSET:
            field_dict["gateways"] = gateways

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.xero_choice import XeroChoice # noqa: PLC0415
        d = dict(src_dict)
        _revenue_accounts = d.pop("revenueAccounts", UNSET)
        revenue_accounts: list[XeroChoice] | Unset = UNSET
        if _revenue_accounts is not UNSET:
            revenue_accounts = []
            for revenue_accounts_item_data in _revenue_accounts:
                revenue_accounts_item = XeroChoice.from_dict(revenue_accounts_item_data)



                revenue_accounts.append(revenue_accounts_item)


        _payment_accounts = d.pop("paymentAccounts", UNSET)
        payment_accounts: list[XeroChoice] | Unset = UNSET
        if _payment_accounts is not UNSET:
            payment_accounts = []
            for payment_accounts_item_data in _payment_accounts:
                payment_accounts_item = XeroChoice.from_dict(payment_accounts_item_data)



                payment_accounts.append(payment_accounts_item)


        _tax_rates = d.pop("taxRates", UNSET)
        tax_rates: list[XeroChoice] | Unset = UNSET
        if _tax_rates is not UNSET:
            tax_rates = []
            for tax_rates_item_data in _tax_rates:
                tax_rates_item = XeroChoice.from_dict(tax_rates_item_data)



                tax_rates.append(tax_rates_item)


        gateways = cast(list[str], d.pop("gateways", UNSET))


        xero_mapping_choices = cls(
            revenue_accounts=revenue_accounts,
            payment_accounts=payment_accounts,
            tax_rates=tax_rates,
            gateways=gateways,
        )


        xero_mapping_choices.additional_properties = d
        return xero_mapping_choices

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
