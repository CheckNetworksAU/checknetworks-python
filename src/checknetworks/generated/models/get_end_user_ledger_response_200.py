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
  from ..models.end_user_ledger_entry import EndUserLedgerEntry





T = TypeVar("T", bound="GetEndUserLedgerResponse200")



@_attrs_define
class GetEndUserLedgerResponse200:
    """ 
        Attributes:
            end_user (str | Unset):
            from_ (datetime.date | Unset):
            to (datetime.date | Unset):
            opening_balance (str | Unset):
            closing_balance (str | Unset):
            currency (str | Unset):
            next_cursor (None | str | Unset):
            results (list[EndUserLedgerEntry] | Unset):
     """

    end_user: str | Unset = UNSET
    from_: datetime.date | Unset = UNSET
    to: datetime.date | Unset = UNSET
    opening_balance: str | Unset = UNSET
    closing_balance: str | Unset = UNSET
    currency: str | Unset = UNSET
    next_cursor: None | str | Unset = UNSET
    results: list[EndUserLedgerEntry] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_ledger_entry import EndUserLedgerEntry # noqa: PLC0415
        end_user = self.end_user

        from_: str | Unset = UNSET
        if not isinstance(self.from_, Unset):
            from_ = self.from_.isoformat()

        to: str | Unset = UNSET
        if not isinstance(self.to, Unset):
            to = self.to.isoformat()

        opening_balance = self.opening_balance

        closing_balance = self.closing_balance

        currency = self.currency

        next_cursor: None | str | Unset
        if isinstance(self.next_cursor, Unset):
            next_cursor = UNSET
        else:
            next_cursor = self.next_cursor

        results: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.results, Unset):
            results = []
            for results_item_data in self.results:
                results_item = results_item_data.to_dict()
                results.append(results_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if opening_balance is not UNSET:
            field_dict["openingBalance"] = opening_balance
        if closing_balance is not UNSET:
            field_dict["closingBalance"] = closing_balance
        if currency is not UNSET:
            field_dict["currency"] = currency
        if next_cursor is not UNSET:
            field_dict["nextCursor"] = next_cursor
        if results is not UNSET:
            field_dict["results"] = results

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.end_user_ledger_entry import EndUserLedgerEntry # noqa: PLC0415
        d = dict(src_dict)
        end_user = d.pop("endUser", UNSET)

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

        closing_balance = d.pop("closingBalance", UNSET)

        currency = d.pop("currency", UNSET)

        def _parse_next_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_cursor = _parse_next_cursor(d.pop("nextCursor", UNSET))


        _results = d.pop("results", UNSET)
        results: list[EndUserLedgerEntry] | Unset = UNSET
        if _results is not UNSET:
            results = []
            for results_item_data in _results:
                results_item = EndUserLedgerEntry.from_dict(results_item_data)



                results.append(results_item)


        get_end_user_ledger_response_200 = cls(
            end_user=end_user,
            from_=from_,
            to=to,
            opening_balance=opening_balance,
            closing_balance=closing_balance,
            currency=currency,
            next_cursor=next_cursor,
            results=results,
        )


        get_end_user_ledger_response_200.additional_properties = d
        return get_end_user_ledger_response_200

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
