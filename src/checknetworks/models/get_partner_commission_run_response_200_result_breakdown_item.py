from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="GetPartnerCommissionRunResponse200ResultBreakdownItem")



@_attrs_define
class GetPartnerCommissionRunResponse200ResultBreakdownItem:
    """ 
        Attributes:
            client (str | Unset):
            product (str | Unset):
            repayment (bool | Unset): An invoice paid again after a clawback, earning its commission back.
            revenue_ex_gst (str | Unset):
            revenue_gst (str | Unset):
            revenue_inc_gst (str | Unset):
            rate_percent (str | Unset):
            commission_ex_gst (str | Unset):
            commission_gst (str | Unset):
            commission_inc_gst (str | Unset):
     """

    client: str | Unset = UNSET
    product: str | Unset = UNSET
    repayment: bool | Unset = UNSET
    revenue_ex_gst: str | Unset = UNSET
    revenue_gst: str | Unset = UNSET
    revenue_inc_gst: str | Unset = UNSET
    rate_percent: str | Unset = UNSET
    commission_ex_gst: str | Unset = UNSET
    commission_gst: str | Unset = UNSET
    commission_inc_gst: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        client = self.client

        product = self.product

        repayment = self.repayment

        revenue_ex_gst = self.revenue_ex_gst

        revenue_gst = self.revenue_gst

        revenue_inc_gst = self.revenue_inc_gst

        rate_percent = self.rate_percent

        commission_ex_gst = self.commission_ex_gst

        commission_gst = self.commission_gst

        commission_inc_gst = self.commission_inc_gst


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if client is not UNSET:
            field_dict["client"] = client
        if product is not UNSET:
            field_dict["product"] = product
        if repayment is not UNSET:
            field_dict["repayment"] = repayment
        if revenue_ex_gst is not UNSET:
            field_dict["revenueExGst"] = revenue_ex_gst
        if revenue_gst is not UNSET:
            field_dict["revenueGst"] = revenue_gst
        if revenue_inc_gst is not UNSET:
            field_dict["revenueIncGst"] = revenue_inc_gst
        if rate_percent is not UNSET:
            field_dict["ratePercent"] = rate_percent
        if commission_ex_gst is not UNSET:
            field_dict["commissionExGst"] = commission_ex_gst
        if commission_gst is not UNSET:
            field_dict["commissionGst"] = commission_gst
        if commission_inc_gst is not UNSET:
            field_dict["commissionIncGst"] = commission_inc_gst

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        client = d.pop("client", UNSET)

        product = d.pop("product", UNSET)

        repayment = d.pop("repayment", UNSET)

        revenue_ex_gst = d.pop("revenueExGst", UNSET)

        revenue_gst = d.pop("revenueGst", UNSET)

        revenue_inc_gst = d.pop("revenueIncGst", UNSET)

        rate_percent = d.pop("ratePercent", UNSET)

        commission_ex_gst = d.pop("commissionExGst", UNSET)

        commission_gst = d.pop("commissionGst", UNSET)

        commission_inc_gst = d.pop("commissionIncGst", UNSET)

        get_partner_commission_run_response_200_result_breakdown_item = cls(
            client=client,
            product=product,
            repayment=repayment,
            revenue_ex_gst=revenue_ex_gst,
            revenue_gst=revenue_gst,
            revenue_inc_gst=revenue_inc_gst,
            rate_percent=rate_percent,
            commission_ex_gst=commission_ex_gst,
            commission_gst=commission_gst,
            commission_inc_gst=commission_inc_gst,
        )


        get_partner_commission_run_response_200_result_breakdown_item.additional_properties = d
        return get_partner_commission_run_response_200_result_breakdown_item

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
