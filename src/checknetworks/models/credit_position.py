from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.credit_position_account_type import check_credit_position_account_type
from ..models.credit_position_account_type import CreditPositionAccountType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CreditPosition")



@_attrs_define
class CreditPosition:
    """ Where your account stands with us. It means the same on a prepaid and a postpaid account. `amountOwed` includes GST,
    as your invoices do. The credit line is read as credit control reads it and the portal dashboard shows it. It is
    without GST, and credit used is what you owe plus usage not yet invoiced. Your services are held when
    `availableCredit` reaches zero.

        Attributes:
            account_type (CreditPositionAccountType | Unset):
            amount_owed (str | Unset): What you owe us on invoices, less payments and credits, with GST. Positive when you
                owe us. Negative when you hold credit with us. Example: 125.00.
            credit_limit (str | Unset): Your credit limit with us, without GST. Two decimals. Example: 5000.00.
            credit_used (str | Unset): How much of the credit limit is used, without GST. It is what you owe plus usage not
                yet invoiced. Never below `0.00`. Example: 1130.00.
            available_credit (str | Unset): The credit limit less credit used, without GST. Below zero when you are over
                your limit. Example: 3870.00.
            credit_used_percent (int | Unset): Credit used as a whole percentage of the limit. We send credit warnings at
                80, 90, 95 and 100% of this figure. Example: 22.
     """

    account_type: CreditPositionAccountType | Unset = UNSET
    amount_owed: str | Unset = UNSET
    credit_limit: str | Unset = UNSET
    credit_used: str | Unset = UNSET
    available_credit: str | Unset = UNSET
    credit_used_percent: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        account_type: str | Unset = UNSET
        if not isinstance(self.account_type, Unset):
            account_type = self.account_type


        amount_owed = self.amount_owed

        credit_limit = self.credit_limit

        credit_used = self.credit_used

        available_credit = self.available_credit

        credit_used_percent = self.credit_used_percent


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if account_type is not UNSET:
            field_dict["accountType"] = account_type
        if amount_owed is not UNSET:
            field_dict["amountOwed"] = amount_owed
        if credit_limit is not UNSET:
            field_dict["creditLimit"] = credit_limit
        if credit_used is not UNSET:
            field_dict["creditUsed"] = credit_used
        if available_credit is not UNSET:
            field_dict["availableCredit"] = available_credit
        if credit_used_percent is not UNSET:
            field_dict["creditUsedPercent"] = credit_used_percent

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _account_type = d.pop("accountType", UNSET)
        account_type: CreditPositionAccountType | Unset
        if isinstance(_account_type,  Unset):
            account_type = UNSET
        else:
            account_type = check_credit_position_account_type(_account_type)




        amount_owed = d.pop("amountOwed", UNSET)

        credit_limit = d.pop("creditLimit", UNSET)

        credit_used = d.pop("creditUsed", UNSET)

        available_credit = d.pop("availableCredit", UNSET)

        credit_used_percent = d.pop("creditUsedPercent", UNSET)

        credit_position = cls(
            account_type=account_type,
            amount_owed=amount_owed,
            credit_limit=credit_limit,
            credit_used=credit_used,
            available_credit=available_credit,
            credit_used_percent=credit_used_percent,
        )


        credit_position.additional_properties = d
        return credit_position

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
