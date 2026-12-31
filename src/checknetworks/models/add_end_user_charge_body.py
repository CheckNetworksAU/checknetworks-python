from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.add_end_user_charge_body_billing_type_1 import AddEndUserChargeBodyBillingType1
from ..models.add_end_user_charge_body_billing_type_1 import check_add_end_user_charge_body_billing_type_1
from ..models.add_end_user_charge_body_billing_type_2_type_1 import AddEndUserChargeBodyBillingType2Type1
from ..models.add_end_user_charge_body_billing_type_2_type_1 import check_add_end_user_charge_body_billing_type_2_type_1
from ..models.add_end_user_charge_body_billing_type_3_type_1 import AddEndUserChargeBodyBillingType3Type1
from ..models.add_end_user_charge_body_billing_type_3_type_1 import check_add_end_user_charge_body_billing_type_3_type_1
from ..models.add_end_user_charge_body_kind import AddEndUserChargeBodyKind
from ..models.add_end_user_charge_body_kind import check_add_end_user_charge_body_kind
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="AddEndUserChargeBody")



@_attrs_define
class AddEndUserChargeBody:
    """ 
        Attributes:
            kind (AddEndUserChargeBodyKind):
            description (str):  Example: Managed Wi-Fi support.
            amount (float | str): Ex-GST, in dollars, up to two decimals. Example: 25.00.
            starts_on (datetime.date): The start date (recurring) or the date of the charge (once-off).
            ends_on (datetime.date | None | Unset): Recurring only. The last day it bills.
            billing (AddEndUserChargeBodyBillingType1 | AddEndUserChargeBodyBillingType2Type1 |
                AddEndUserChargeBodyBillingType3Type1 | None | Unset): Recurring only. Required when `startsOn` is before the
                end user's current billing period.
            bill_from (datetime.date | None | Unset): With `billing` `later`, the first day to bill from. Not before
                `startsOn`.
     """

    kind: AddEndUserChargeBodyKind
    description: str
    amount: float | str
    starts_on: datetime.date
    ends_on: datetime.date | None | Unset = UNSET
    billing: AddEndUserChargeBodyBillingType1 | AddEndUserChargeBodyBillingType2Type1 | AddEndUserChargeBodyBillingType3Type1 | None | Unset = UNSET
    bill_from: datetime.date | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        description = self.description

        amount: float | str
        amount = self.amount

        starts_on = self.starts_on.isoformat()

        ends_on: None | str | Unset
        if isinstance(self.ends_on, Unset):
            ends_on = UNSET
        elif isinstance(self.ends_on, datetime.date):
            ends_on = self.ends_on.isoformat()
        else:
            ends_on = self.ends_on

        billing: None | str | Unset
        if isinstance(self.billing, Unset):
            billing = UNSET
        elif isinstance(self.billing, str):
            billing = self.billing
        elif isinstance(self.billing, str):
            billing = self.billing
        elif isinstance(self.billing, str):
            billing = self.billing
        else:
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
            "kind": kind,
            "description": description,
            "amount": amount,
            "startsOn": starts_on,
        })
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
        kind = check_add_end_user_charge_body_kind(d.pop("kind"))




        description = d.pop("description")

        def _parse_amount(data: object) -> float | str:
            return cast(float | str, data)

        amount = _parse_amount(d.pop("amount"))


        starts_on = datetime.date.fromisoformat(d.pop("startsOn"))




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


        def _parse_billing(data: object) -> AddEndUserChargeBodyBillingType1 | AddEndUserChargeBodyBillingType2Type1 | AddEndUserChargeBodyBillingType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                billing_type_1 = check_add_end_user_charge_body_billing_type_1(data)



                return billing_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                billing_type_2_type_1 = check_add_end_user_charge_body_billing_type_2_type_1(data)



                return billing_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                billing_type_3_type_1 = check_add_end_user_charge_body_billing_type_3_type_1(data)



                return billing_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AddEndUserChargeBodyBillingType1 | AddEndUserChargeBodyBillingType2Type1 | AddEndUserChargeBodyBillingType3Type1 | None | Unset, data)

        billing = _parse_billing(d.pop("billing", UNSET))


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


        add_end_user_charge_body = cls(
            kind=kind,
            description=description,
            amount=amount,
            starts_on=starts_on,
            ends_on=ends_on,
            billing=billing,
            bill_from=bill_from,
        )


        add_end_user_charge_body.additional_properties = d
        return add_end_user_charge_body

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
