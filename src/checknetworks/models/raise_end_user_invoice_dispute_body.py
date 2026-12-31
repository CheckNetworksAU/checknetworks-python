from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="RaiseEndUserInvoiceDisputeBody")



@_attrs_define
class RaiseEndUserInvoiceDisputeBody:
    """ 
        Attributes:
            portal_user (UUID): The end user's login raising it, by its `id` from `GET /end-users/{endUser}/logins`.
            amount (str): The amount disputed, with GST, as a dollar string. Example: 45.00.
            reason (str): What the end user says is wrong. Example: The call-out fee should not be on this bill..
            invoice_line_id (None | Unset | UUID): The line disputed, by its `id` from the invoice's `lines`. Leave it out
                for the invoice as a whole.
     """

    portal_user: UUID
    amount: str
    reason: str
    invoice_line_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        portal_user = str(self.portal_user)

        amount = self.amount

        reason = self.reason

        invoice_line_id: None | str | Unset
        if isinstance(self.invoice_line_id, Unset):
            invoice_line_id = UNSET
        elif isinstance(self.invoice_line_id, UUID):
            invoice_line_id = str(self.invoice_line_id)
        else:
            invoice_line_id = self.invoice_line_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "portalUser": portal_user,
            "amount": amount,
            "reason": reason,
        })
        if invoice_line_id is not UNSET:
            field_dict["invoiceLineId"] = invoice_line_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        portal_user = UUID(d.pop("portalUser"))




        amount = d.pop("amount")

        reason = d.pop("reason")

        def _parse_invoice_line_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                invoice_line_id_type_0 = UUID(data)



                return invoice_line_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        invoice_line_id = _parse_invoice_line_id(d.pop("invoiceLineId", UNSET))


        raise_end_user_invoice_dispute_body = cls(
            portal_user=portal_user,
            amount=amount,
            reason=reason,
            invoice_line_id=invoice_line_id,
        )


        raise_end_user_invoice_dispute_body.additional_properties = d
        return raise_end_user_invoice_dispute_body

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
