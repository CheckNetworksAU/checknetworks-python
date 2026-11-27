from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_end_user_ledger_adjustment_response_200_result_direction import check_post_end_user_ledger_adjustment_response_200_result_direction
from ..models.post_end_user_ledger_adjustment_response_200_result_direction import PostEndUserLedgerAdjustmentResponse200ResultDirection
from ..models.post_end_user_ledger_adjustment_response_200_result_type import check_post_end_user_ledger_adjustment_response_200_result_type
from ..models.post_end_user_ledger_adjustment_response_200_result_type import PostEndUserLedgerAdjustmentResponse200ResultType
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="PostEndUserLedgerAdjustmentResponse200Result")



@_attrs_define
class PostEndUserLedgerAdjustmentResponse200Result:
    """ 
        Attributes:
            id (str | Unset):
            type_ (PostEndUserLedgerAdjustmentResponse200ResultType | Unset):
            direction (PostEndUserLedgerAdjustmentResponse200ResultDirection | Unset):
            amount_ex_gst (str | Unset):
            amount_gst (str | Unset):
            amount_inc_gst (str | Unset):
            currency (str | Unset):
            description (None | str | Unset):
            date (datetime.date | None | Unset): The day it was posted, on your account's time zone.
            balance (str | Unset): What the end user owes now.
     """

    id: str | Unset = UNSET
    type_: PostEndUserLedgerAdjustmentResponse200ResultType | Unset = UNSET
    direction: PostEndUserLedgerAdjustmentResponse200ResultDirection | Unset = UNSET
    amount_ex_gst: str | Unset = UNSET
    amount_gst: str | Unset = UNSET
    amount_inc_gst: str | Unset = UNSET
    currency: str | Unset = UNSET
    description: None | str | Unset = UNSET
    date: datetime.date | None | Unset = UNSET
    balance: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        direction: str | Unset = UNSET
        if not isinstance(self.direction, Unset):
            direction = self.direction


        amount_ex_gst = self.amount_ex_gst

        amount_gst = self.amount_gst

        amount_inc_gst = self.amount_inc_gst

        currency = self.currency

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        date: None | str | Unset
        if isinstance(self.date, Unset):
            date = UNSET
        elif isinstance(self.date, datetime.date):
            date = self.date.isoformat()
        else:
            date = self.date

        balance = self.balance


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if type_ is not UNSET:
            field_dict["type"] = type_
        if direction is not UNSET:
            field_dict["direction"] = direction
        if amount_ex_gst is not UNSET:
            field_dict["amountExGst"] = amount_ex_gst
        if amount_gst is not UNSET:
            field_dict["amountGst"] = amount_gst
        if amount_inc_gst is not UNSET:
            field_dict["amountIncGst"] = amount_inc_gst
        if currency is not UNSET:
            field_dict["currency"] = currency
        if description is not UNSET:
            field_dict["description"] = description
        if date is not UNSET:
            field_dict["date"] = date
        if balance is not UNSET:
            field_dict["balance"] = balance

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: PostEndUserLedgerAdjustmentResponse200ResultType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_post_end_user_ledger_adjustment_response_200_result_type(_type_)




        _direction = d.pop("direction", UNSET)
        direction: PostEndUserLedgerAdjustmentResponse200ResultDirection | Unset
        if isinstance(_direction,  Unset):
            direction = UNSET
        else:
            direction = check_post_end_user_ledger_adjustment_response_200_result_direction(_direction)




        amount_ex_gst = d.pop("amountExGst", UNSET)

        amount_gst = d.pop("amountGst", UNSET)

        amount_inc_gst = d.pop("amountIncGst", UNSET)

        currency = d.pop("currency", UNSET)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_type_0 = datetime.date.fromisoformat(data)



                return date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        date = _parse_date(d.pop("date", UNSET))


        balance = d.pop("balance", UNSET)

        post_end_user_ledger_adjustment_response_200_result = cls(
            id=id,
            type_=type_,
            direction=direction,
            amount_ex_gst=amount_ex_gst,
            amount_gst=amount_gst,
            amount_inc_gst=amount_inc_gst,
            currency=currency,
            description=description,
            date=date,
            balance=balance,
        )


        post_end_user_ledger_adjustment_response_200_result.additional_properties = d
        return post_end_user_ledger_adjustment_response_200_result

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
