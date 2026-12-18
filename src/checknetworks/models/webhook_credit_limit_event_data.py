from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="WebhookCreditLimitEventData")



@_attrs_define
class WebhookCreditLimitEventData:
    """ 
        Attributes:
            previous_limit_ex_gst (str): The limit before the change, without GST, as a dollar string. Example: 5000.00.
            previous_limit_gst (str): The GST on the previous limit. Example: 500.00.
            previous_limit_inc_gst (str): The previous limit with GST. Example: 5500.00.
            limit_ex_gst (str): The limit now, without GST. Credit control blocks new calls and messages when what you owe
                plus unbilled usage reaches it. Example: 8000.00.
            limit_gst (str): The GST on the new limit. Example: 800.00.
            limit_inc_gst (str): The new limit with GST. Example: 8800.00.
            currency (str):  Example: AUD.
            reason (str): Why our staff made the change. Example: Raised for the new SIP trunks you ordered..
     """

    previous_limit_ex_gst: str
    previous_limit_gst: str
    previous_limit_inc_gst: str
    limit_ex_gst: str
    limit_gst: str
    limit_inc_gst: str
    currency: str
    reason: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        previous_limit_ex_gst = self.previous_limit_ex_gst

        previous_limit_gst = self.previous_limit_gst

        previous_limit_inc_gst = self.previous_limit_inc_gst

        limit_ex_gst = self.limit_ex_gst

        limit_gst = self.limit_gst

        limit_inc_gst = self.limit_inc_gst

        currency = self.currency

        reason = self.reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "previousLimitExGst": previous_limit_ex_gst,
            "previousLimitGst": previous_limit_gst,
            "previousLimitIncGst": previous_limit_inc_gst,
            "limitExGst": limit_ex_gst,
            "limitGst": limit_gst,
            "limitIncGst": limit_inc_gst,
            "currency": currency,
            "reason": reason,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        previous_limit_ex_gst = d.pop("previousLimitExGst")

        previous_limit_gst = d.pop("previousLimitGst")

        previous_limit_inc_gst = d.pop("previousLimitIncGst")

        limit_ex_gst = d.pop("limitExGst")

        limit_gst = d.pop("limitGst")

        limit_inc_gst = d.pop("limitIncGst")

        currency = d.pop("currency")

        reason = d.pop("reason")

        webhook_credit_limit_event_data = cls(
            previous_limit_ex_gst=previous_limit_ex_gst,
            previous_limit_gst=previous_limit_gst,
            previous_limit_inc_gst=previous_limit_inc_gst,
            limit_ex_gst=limit_ex_gst,
            limit_gst=limit_gst,
            limit_inc_gst=limit_inc_gst,
            currency=currency,
            reason=reason,
        )


        webhook_credit_limit_event_data.additional_properties = d
        return webhook_credit_limit_event_data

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
