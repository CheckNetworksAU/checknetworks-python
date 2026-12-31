from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.hardship_case_instalments_item_status import check_hardship_case_instalments_item_status
from ..models.hardship_case_instalments_item_status import HardshipCaseInstalmentsItemStatus
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="HardshipCaseInstalmentsItem")



@_attrs_define
class HardshipCaseInstalmentsItem:
    """ 
        Attributes:
            due_on (datetime.date | Unset):
            amount (str | Unset):  Example: 50.00.
            status (HardshipCaseInstalmentsItemStatus | Unset): Checked once a day against the end user's payments, oldest
                instalment first, if you bill them through us. Otherwise it stays `due`. `missed` is 3 days after the date with
                the instalment not paid in full.
            paid_on (datetime.date | None | Unset): The day of the payment that paid it, on your calendar. Null while it is
                not `paid`, and on one paid before we kept the day.
     """

    due_on: datetime.date | Unset = UNSET
    amount: str | Unset = UNSET
    status: HardshipCaseInstalmentsItemStatus | Unset = UNSET
    paid_on: datetime.date | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        due_on: str | Unset = UNSET
        if not isinstance(self.due_on, Unset):
            due_on = self.due_on.isoformat()

        amount = self.amount

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        paid_on: None | str | Unset
        if isinstance(self.paid_on, Unset):
            paid_on = UNSET
        elif isinstance(self.paid_on, datetime.date):
            paid_on = self.paid_on.isoformat()
        else:
            paid_on = self.paid_on


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if due_on is not UNSET:
            field_dict["dueOn"] = due_on
        if amount is not UNSET:
            field_dict["amount"] = amount
        if status is not UNSET:
            field_dict["status"] = status
        if paid_on is not UNSET:
            field_dict["paidOn"] = paid_on

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _due_on = d.pop("dueOn", UNSET)
        due_on: datetime.date | Unset
        if isinstance(_due_on,  Unset):
            due_on = UNSET
        else:
            due_on = datetime.date.fromisoformat(_due_on)




        amount = d.pop("amount", UNSET)

        _status = d.pop("status", UNSET)
        status: HardshipCaseInstalmentsItemStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_hardship_case_instalments_item_status(_status)




        def _parse_paid_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                paid_on_type_0 = datetime.date.fromisoformat(data)



                return paid_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        paid_on = _parse_paid_on(d.pop("paidOn", UNSET))


        hardship_case_instalments_item = cls(
            due_on=due_on,
            amount=amount,
            status=status,
            paid_on=paid_on,
        )


        hardship_case_instalments_item.additional_properties = d
        return hardship_case_instalments_item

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
