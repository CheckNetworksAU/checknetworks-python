from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_end_user_deposit_event_body_type import check_create_end_user_deposit_event_body_type
from ..models.create_end_user_deposit_event_body_type import CreateEndUserDepositEventBodyType
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="CreateEndUserDepositEventBody")



@_attrs_define
class CreateEndUserDepositEventBody:
    """ 
        Attributes:
            type_ (CreateEndUserDepositEventBodyType):
            on (datetime.date): The day it happened, today or earlier. Example: 2026-08-31.
            amount (None | str | Unset): Dollars. Required for `use` and `repaid`. Example: 50.00.
     """

    type_: CreateEndUserDepositEventBodyType
    on: datetime.date
    amount: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_: str = self.type_

        on = self.on.isoformat()

        amount: None | str | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "on": on,
        })
        if amount is not UNSET:
            field_dict["amount"] = amount

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = check_create_end_user_deposit_event_body_type(d.pop("type"))




        on = datetime.date.fromisoformat(d.pop("on"))




        def _parse_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))


        create_end_user_deposit_event_body = cls(
            type_=type_,
            on=on,
            amount=amount,
        )


        create_end_user_deposit_event_body.additional_properties = d
        return create_end_user_deposit_event_body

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
