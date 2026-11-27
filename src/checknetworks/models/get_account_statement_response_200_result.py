from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.get_account_statement_response_200_result_lines_item import GetAccountStatementResponse200ResultLinesItem





T = TypeVar("T", bound="GetAccountStatementResponse200Result")



@_attrs_define
class GetAccountStatementResponse200Result:
    """ 
        Attributes:
            from_ (datetime.date | Unset):
            to (datetime.date | Unset):
            opening_balance (str | Unset):  Example: 250.00.
            total_debits (str | Unset):
            total_credits (str | Unset):
            closing_balance (str | Unset):
            currency (str | Unset):  Example: AUD.
            lines (list[GetAccountStatementResponse200ResultLinesItem] | Unset):
     """

    from_: datetime.date | Unset = UNSET
    to: datetime.date | Unset = UNSET
    opening_balance: str | Unset = UNSET
    total_debits: str | Unset = UNSET
    total_credits: str | Unset = UNSET
    closing_balance: str | Unset = UNSET
    currency: str | Unset = UNSET
    lines: list[GetAccountStatementResponse200ResultLinesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_account_statement_response_200_result_lines_item import GetAccountStatementResponse200ResultLinesItem # noqa: PLC0415
        from_: str | Unset = UNSET
        if not isinstance(self.from_, Unset):
            from_ = self.from_.isoformat()

        to: str | Unset = UNSET
        if not isinstance(self.to, Unset):
            to = self.to.isoformat()

        opening_balance = self.opening_balance

        total_debits = self.total_debits

        total_credits = self.total_credits

        closing_balance = self.closing_balance

        currency = self.currency

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if opening_balance is not UNSET:
            field_dict["openingBalance"] = opening_balance
        if total_debits is not UNSET:
            field_dict["totalDebits"] = total_debits
        if total_credits is not UNSET:
            field_dict["totalCredits"] = total_credits
        if closing_balance is not UNSET:
            field_dict["closingBalance"] = closing_balance
        if currency is not UNSET:
            field_dict["currency"] = currency
        if lines is not UNSET:
            field_dict["lines"] = lines

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_account_statement_response_200_result_lines_item import GetAccountStatementResponse200ResultLinesItem # noqa: PLC0415
        d = dict(src_dict)
        _from_ = d.pop("from", UNSET)
        from_: datetime.date | Unset
        if isinstance(_from_,  Unset):
            from_ = UNSET
        else:
            from_ = datetime.date.fromisoformat(_from_)




        _to = d.pop("to", UNSET)
        to: datetime.date | Unset
        if isinstance(_to,  Unset):
            to = UNSET
        else:
            to = datetime.date.fromisoformat(_to)




        opening_balance = d.pop("openingBalance", UNSET)

        total_debits = d.pop("totalDebits", UNSET)

        total_credits = d.pop("totalCredits", UNSET)

        closing_balance = d.pop("closingBalance", UNSET)

        currency = d.pop("currency", UNSET)

        _lines = d.pop("lines", UNSET)
        lines: list[GetAccountStatementResponse200ResultLinesItem] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = GetAccountStatementResponse200ResultLinesItem.from_dict(lines_item_data)



                lines.append(lines_item)


        get_account_statement_response_200_result = cls(
            from_=from_,
            to=to,
            opening_balance=opening_balance,
            total_debits=total_debits,
            total_credits=total_credits,
            closing_balance=closing_balance,
            currency=currency,
            lines=lines,
        )


        get_account_statement_response_200_result.additional_properties = d
        return get_account_statement_response_200_result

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
