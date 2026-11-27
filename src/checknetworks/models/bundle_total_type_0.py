from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="BundleTotalType0")



@_attrs_define
class BundleTotalType0:
    """ The running total of the bundle's draft data orders at today's prices, as the portal's bundle page shows it. It adds
    up each draft's `price`. A draft with no plan yet, or one your prices do not cover, is counted in `unpricedDrafts`
    and left out of the sum. Number orders and the trunk are not in it. Null for a key without `billing:read`.

        Attributes:
            currency (str):  Example: AUD.
            monthly_ex_gst (str):  Example: 790.00.
            monthly_gst (str):  Example: 79.00.
            monthly_inc_gst (str):  Example: 869.00.
            one_off_ex_gst (str):  Example: 990.00.
            one_off_gst (str):  Example: 99.00.
            one_off_inc_gst (str):  Example: 1089.00.
            priced_drafts (int): How many draft data orders are in the sum.
            unpriced_drafts (int): How many draft data orders have no price yet, and are left out of the sum.
     """

    currency: str
    monthly_ex_gst: str
    monthly_gst: str
    monthly_inc_gst: str
    one_off_ex_gst: str
    one_off_gst: str
    one_off_inc_gst: str
    priced_drafts: int
    unpriced_drafts: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        currency = self.currency

        monthly_ex_gst = self.monthly_ex_gst

        monthly_gst = self.monthly_gst

        monthly_inc_gst = self.monthly_inc_gst

        one_off_ex_gst = self.one_off_ex_gst

        one_off_gst = self.one_off_gst

        one_off_inc_gst = self.one_off_inc_gst

        priced_drafts = self.priced_drafts

        unpriced_drafts = self.unpriced_drafts


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "currency": currency,
            "monthlyExGst": monthly_ex_gst,
            "monthlyGst": monthly_gst,
            "monthlyIncGst": monthly_inc_gst,
            "oneOffExGst": one_off_ex_gst,
            "oneOffGst": one_off_gst,
            "oneOffIncGst": one_off_inc_gst,
            "pricedDrafts": priced_drafts,
            "unpricedDrafts": unpriced_drafts,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        currency = d.pop("currency")

        monthly_ex_gst = d.pop("monthlyExGst")

        monthly_gst = d.pop("monthlyGst")

        monthly_inc_gst = d.pop("monthlyIncGst")

        one_off_ex_gst = d.pop("oneOffExGst")

        one_off_gst = d.pop("oneOffGst")

        one_off_inc_gst = d.pop("oneOffIncGst")

        priced_drafts = d.pop("pricedDrafts")

        unpriced_drafts = d.pop("unpricedDrafts")

        bundle_total_type_0 = cls(
            currency=currency,
            monthly_ex_gst=monthly_ex_gst,
            monthly_gst=monthly_gst,
            monthly_inc_gst=monthly_inc_gst,
            one_off_ex_gst=one_off_ex_gst,
            one_off_gst=one_off_gst,
            one_off_inc_gst=one_off_inc_gst,
            priced_drafts=priced_drafts,
            unpriced_drafts=unpriced_drafts,
        )


        bundle_total_type_0.additional_properties = d
        return bundle_total_type_0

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
