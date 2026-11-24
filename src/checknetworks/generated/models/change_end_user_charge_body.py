from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.change_end_user_charge_body_billing import ChangeEndUserChargeBodyBilling
from ..models.change_end_user_charge_body_billing import check_change_end_user_charge_body_billing
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="ChangeEndUserChargeBody")



@_attrs_define
class ChangeEndUserChargeBody:
    """ 
        Attributes:
            description (str | Unset):
            amount (float | str | Unset):  Example: 30.00.
            starts_on (datetime.date | Unset):
            ends_on (datetime.date | None | Unset):
            billing (ChangeEndUserChargeBodyBilling | Unset):
            bill_from (datetime.date | None | Unset):
     """

    description: str | Unset = UNSET
    amount: float | str | Unset = UNSET
    starts_on: datetime.date | Unset = UNSET
    ends_on: datetime.date | None | Unset = UNSET
    billing: ChangeEndUserChargeBodyBilling | Unset = UNSET
    bill_from: datetime.date | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        description = self.description

        amount: float | str | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        starts_on: str | Unset = UNSET
        if not isinstance(self.starts_on, Unset):
            starts_on = self.starts_on.isoformat()

        ends_on: None | str | Unset
        if isinstance(self.ends_on, Unset):
            ends_on = UNSET
        elif isinstance(self.ends_on, datetime.date):
            ends_on = self.ends_on.isoformat()
        else:
            ends_on = self.ends_on

        billing: str | Unset = UNSET
        if not isinstance(self.billing, Unset):
            billing = self.billing


        bill_from: None | str | Unset
        if isinstance(self.bill_from, Unset):
            bill_from = UNSET
        elif isinstance(self.bill_from, datetime.date):
            bill_from = self.bill_from.isoformat()
        else:
            bill_from = self.bill_from


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if description is not UNSET:
            field_dict["description"] = description
        if amount is not UNSET:
            field_dict["amount"] = amount
        if starts_on is not UNSET:
            field_dict["startsOn"] = starts_on
        if ends_on is not UNSET:
            field_dict["endsOn"] = ends_on
        if billing is not UNSET:
            field_dict["billing"] = billing
        if bill_from is not UNSET:
            field_dict["billFrom"] = bill_from

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        description = d.pop("description", UNSET)

        def _parse_amount(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))


        _starts_on = d.pop("startsOn", UNSET)
        starts_on: datetime.date | Unset
        if isinstance(_starts_on,  Unset):
            starts_on = UNSET
        else:
            starts_on = datetime.date.fromisoformat(_starts_on)




        def _parse_ends_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ends_on_type_0 = datetime.date.fromisoformat(data)



                return ends_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        ends_on = _parse_ends_on(d.pop("endsOn", UNSET))


        _billing = d.pop("billing", UNSET)
        billing: ChangeEndUserChargeBodyBilling | Unset
        if isinstance(_billing,  Unset):
            billing = UNSET
        else:
            billing = check_change_end_user_charge_body_billing(_billing)




        def _parse_bill_from(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                bill_from_type_0 = datetime.date.fromisoformat(data)



                return bill_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        bill_from = _parse_bill_from(d.pop("billFrom", UNSET))


        change_end_user_charge_body = cls(
            description=description,
            amount=amount,
            starts_on=starts_on,
            ends_on=ends_on,
            billing=billing,
            bill_from=bill_from,
        )


        change_end_user_charge_body.additional_properties = d
        return change_end_user_charge_body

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
