from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="EndUserCreditAssessmentPaymentHistoryType0")



@_attrs_define
class EndUserCreditAssessmentPaymentHistoryType0:
    """ 
        Attributes:
            invoices (int):
            paid_late (int):
            overdue (int):
            owing (str): Dollars owing that day. Below zero when they were in credit. Example: 49.95.
     """

    invoices: int
    paid_late: int
    overdue: int
    owing: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        invoices = self.invoices

        paid_late = self.paid_late

        overdue = self.overdue

        owing = self.owing


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "invoices": invoices,
            "paidLate": paid_late,
            "overdue": overdue,
            "owing": owing,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        invoices = d.pop("invoices")

        paid_late = d.pop("paidLate")

        overdue = d.pop("overdue")

        owing = d.pop("owing")

        end_user_credit_assessment_payment_history_type_0 = cls(
            invoices=invoices,
            paid_late=paid_late,
            overdue=overdue,
            owing=owing,
        )


        end_user_credit_assessment_payment_history_type_0.additional_properties = d
        return end_user_credit_assessment_payment_history_type_0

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
