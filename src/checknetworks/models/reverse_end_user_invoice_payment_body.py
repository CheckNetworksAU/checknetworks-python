from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="ReverseEndUserInvoicePaymentBody")



@_attrs_define
class ReverseEndUserInvoicePaymentBody:
    """ 
        Attributes:
            reason (str): Why it is reversed, for your own records. The end user never sees it. Example: The transfer was
                recalled by their bank.
            reversed_on (datetime.date | None | Unset): The day the money went back. It must be today or earlier, and
                not before the payment, on your account's calendar. Any other
                day answers 422 on `reversedOn`. Now when left out.
            tell_end_user (bool | Unset): Whether to email the end user, in your name, that the payment
                was reversed and what they owe. An end user who has turned
                off failed payment emails gets none.
                 Default: True.
     """

    reason: str
    reversed_on: datetime.date | None | Unset = UNSET
    tell_end_user: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        reason = self.reason

        reversed_on: None | str | Unset
        if isinstance(self.reversed_on, Unset):
            reversed_on = UNSET
        elif isinstance(self.reversed_on, datetime.date):
            reversed_on = self.reversed_on.isoformat()
        else:
            reversed_on = self.reversed_on

        tell_end_user = self.tell_end_user


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "reason": reason,
        })
        if reversed_on is not UNSET:
            field_dict["reversedOn"] = reversed_on
        if tell_end_user is not UNSET:
            field_dict["tellEndUser"] = tell_end_user

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reason = d.pop("reason")

        def _parse_reversed_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reversed_on_type_0 = datetime.date.fromisoformat(data)



                return reversed_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        reversed_on = _parse_reversed_on(d.pop("reversedOn", UNSET))


        tell_end_user = d.pop("tellEndUser", UNSET)

        reverse_end_user_invoice_payment_body = cls(
            reason=reason,
            reversed_on=reversed_on,
            tell_end_user=tell_end_user,
        )


        reverse_end_user_invoice_payment_body.additional_properties = d
        return reverse_end_user_invoice_payment_body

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
