from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="ListEndUserCreditNoticesResponse200OnHoldItem")



@_attrs_define
class ListEndUserCreditNoticesResponse200OnHoldItem:
    """ 
        Attributes:
            invoice_number (str):  Example: SUB1-2610.
            amount (str): The amount on hold, with GST, in dollars. Example: 45.00.
            action_from (datetime.date | None): The first day you may act on the amount. Null until
                the dispute or complaint is decided.
            end_user_told (bool | None): Whether we emailed the end user that day. When
                `false`, tell them yourself. Null while `actionFrom`
                is null.
     """

    invoice_number: str
    amount: str
    action_from: datetime.date | None
    end_user_told: bool | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        invoice_number = self.invoice_number

        amount = self.amount

        action_from: None | str
        if isinstance(self.action_from, datetime.date):
            action_from = self.action_from.isoformat()
        else:
            action_from = self.action_from

        end_user_told: bool | None
        end_user_told = self.end_user_told


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "invoiceNumber": invoice_number,
            "amount": amount,
            "actionFrom": action_from,
            "endUserTold": end_user_told,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        invoice_number = d.pop("invoiceNumber")

        amount = d.pop("amount")

        def _parse_action_from(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                action_from_type_0 = datetime.date.fromisoformat(data)



                return action_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        action_from = _parse_action_from(d.pop("actionFrom"))


        def _parse_end_user_told(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        end_user_told = _parse_end_user_told(d.pop("endUserTold"))


        list_end_user_credit_notices_response_200_on_hold_item = cls(
            invoice_number=invoice_number,
            amount=amount,
            action_from=action_from,
            end_user_told=end_user_told,
        )


        list_end_user_credit_notices_response_200_on_hold_item.additional_properties = d
        return list_end_user_credit_notices_response_200_on_hold_item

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
