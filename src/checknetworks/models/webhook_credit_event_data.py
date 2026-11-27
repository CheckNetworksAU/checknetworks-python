from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="WebhookCreditEventData")



@_attrs_define
class WebhookCreditEventData:
    """ 
        Attributes:
            credit_used (str): What you owe plus unbilled usage, without GST, as a dollar string. Example: 4500.00.
            credit_limit (str): Your credit limit, without GST. Example: 5000.00.
            available_credit (str): `creditLimit` less `creditUsed`, without GST. Zero or less blocks new calls. It goes
                below zero when you are over. Example: 500.00.
            currency (str):  Example: AUD.
            threshold (int | Unset): The percentage of your credit limit now used. It is one of the warning levels you set,
                or 100 when calls are about to be blocked. On `credit.thresholdReached` only. Example: 90.
     """

    credit_used: str
    credit_limit: str
    available_credit: str
    currency: str
    threshold: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        credit_used = self.credit_used

        credit_limit = self.credit_limit

        available_credit = self.available_credit

        currency = self.currency

        threshold = self.threshold


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "creditUsed": credit_used,
            "creditLimit": credit_limit,
            "availableCredit": available_credit,
            "currency": currency,
        })
        if threshold is not UNSET:
            field_dict["threshold"] = threshold

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        credit_used = d.pop("creditUsed")

        credit_limit = d.pop("creditLimit")

        available_credit = d.pop("availableCredit")

        currency = d.pop("currency")

        threshold = d.pop("threshold", UNSET)

        webhook_credit_event_data = cls(
            credit_used=credit_used,
            credit_limit=credit_limit,
            available_credit=available_credit,
            currency=currency,
            threshold=threshold,
        )


        webhook_credit_event_data.additional_properties = d
        return webhook_credit_event_data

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
