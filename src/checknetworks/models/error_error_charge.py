from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.error_error_charge_period import check_error_error_charge_period
from ..models.error_error_charge_period import ErrorErrorChargePeriod
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="ErrorErrorCharge")



@_attrs_define
class ErrorErrorCharge:
    """ On a `charge_acknowledgement_required` error, the charge the request would incur. Repeat the request accepting it to
    go ahead. Absent on every other error.

        Attributes:
            amount (str): The charge as a decimal dollar amount, without GST. Deprecated. Read `amountExGst`, `amountGst`
                and `amountIncGst` instead. Example: 300.00.
            currency (str):  Example: AUD.
            amount_ex_gst (str | Unset): The charge without GST, as a decimal dollar amount. Example: 300.00.
            amount_gst (str | Unset): The GST on the charge. Example: 30.00.
            amount_inc_gst (str | Unset): The charge with GST. This is what the invoice will show. Example: 330.00.
            contract_ends_on (datetime.date | None | Unset): When the contract the charge comes from ends.
            period (ErrorErrorChargePeriod | Unset): On a recurring charge, such as call recording, how often we bill it.
                The amounts are per period.
     """

    amount: str
    currency: str
    amount_ex_gst: str | Unset = UNSET
    amount_gst: str | Unset = UNSET
    amount_inc_gst: str | Unset = UNSET
    contract_ends_on: datetime.date | None | Unset = UNSET
    period: ErrorErrorChargePeriod | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        currency = self.currency

        amount_ex_gst = self.amount_ex_gst

        amount_gst = self.amount_gst

        amount_inc_gst = self.amount_inc_gst

        contract_ends_on: None | str | Unset
        if isinstance(self.contract_ends_on, Unset):
            contract_ends_on = UNSET
        elif isinstance(self.contract_ends_on, datetime.date):
            contract_ends_on = self.contract_ends_on.isoformat()
        else:
            contract_ends_on = self.contract_ends_on

        period: str | Unset = UNSET
        if not isinstance(self.period, Unset):
            period = self.period



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "amount": amount,
            "currency": currency,
        })
        if amount_ex_gst is not UNSET:
            field_dict["amountExGst"] = amount_ex_gst
        if amount_gst is not UNSET:
            field_dict["amountGst"] = amount_gst
        if amount_inc_gst is not UNSET:
            field_dict["amountIncGst"] = amount_inc_gst
        if contract_ends_on is not UNSET:
            field_dict["contractEndsOn"] = contract_ends_on
        if period is not UNSET:
            field_dict["period"] = period

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        currency = d.pop("currency")

        amount_ex_gst = d.pop("amountExGst", UNSET)

        amount_gst = d.pop("amountGst", UNSET)

        amount_inc_gst = d.pop("amountIncGst", UNSET)

        def _parse_contract_ends_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contract_ends_on_type_0 = datetime.date.fromisoformat(data)



                return contract_ends_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        contract_ends_on = _parse_contract_ends_on(d.pop("contractEndsOn", UNSET))


        _period = d.pop("period", UNSET)
        period: ErrorErrorChargePeriod | Unset
        if isinstance(_period,  Unset):
            period = UNSET
        else:
            period = check_error_error_charge_period(_period)




        error_error_charge = cls(
            amount=amount,
            currency=currency,
            amount_ex_gst=amount_ex_gst,
            amount_gst=amount_gst,
            amount_inc_gst=amount_inc_gst,
            contract_ends_on=contract_ends_on,
            period=period,
        )


        error_error_charge.additional_properties = d
        return error_error_charge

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
