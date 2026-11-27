from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_ledger_entry_direction import check_end_user_ledger_entry_direction
from ..models.end_user_ledger_entry_direction import EndUserLedgerEntryDirection
from ..models.end_user_ledger_entry_type import check_end_user_ledger_entry_type
from ..models.end_user_ledger_entry_type import EndUserLedgerEntryType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.end_user_ledger_entry_document_type_0 import EndUserLedgerEntryDocumentType0





T = TypeVar("T", bound="EndUserLedgerEntry")



@_attrs_define
class EndUserLedgerEntry:
    """ One transaction on an end user's account. Money is a decimal dollar string, including GST unless the field name says
    otherwise.

        Attributes:
            id (UUID): The entry's public id.
            date (datetime.date): The date on your calendar.
            type_ (EndUserLedgerEntryType):
            direction (EndUserLedgerEntryDirection): `debit` adds to what they owe. `credit` takes off it.
            debit (str):  Example: 49.95.
            credit (str):  Example: 0.00.
            balance (str): The running balance after this transaction.
            reference (None | str | Unset): The document number, where there is one.
            description (None | str | Unset):
            amount_ex_gst (str | Unset):
            amount_gst (str | Unset):
            amount_inc_gst (str | Unset):
            paid_on (datetime.date | None | Unset): For an invoice, the day it was paid in full.
            document (EndUserLedgerEntryDocumentType0 | None | Unset):
     """

    id: UUID
    date: datetime.date
    type_: EndUserLedgerEntryType
    direction: EndUserLedgerEntryDirection
    debit: str
    credit: str
    balance: str
    reference: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    amount_ex_gst: str | Unset = UNSET
    amount_gst: str | Unset = UNSET
    amount_inc_gst: str | Unset = UNSET
    paid_on: datetime.date | None | Unset = UNSET
    document: EndUserLedgerEntryDocumentType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_ledger_entry_document_type_0 import EndUserLedgerEntryDocumentType0 # noqa: PLC0415
        id = str(self.id)

        date = self.date.isoformat()

        type_: str = self.type_

        direction: str = self.direction

        debit = self.debit

        credit = self.credit

        balance = self.balance

        reference: None | str | Unset
        if isinstance(self.reference, Unset):
            reference = UNSET
        else:
            reference = self.reference

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        amount_ex_gst = self.amount_ex_gst

        amount_gst = self.amount_gst

        amount_inc_gst = self.amount_inc_gst

        paid_on: None | str | Unset
        if isinstance(self.paid_on, Unset):
            paid_on = UNSET
        elif isinstance(self.paid_on, datetime.date):
            paid_on = self.paid_on.isoformat()
        else:
            paid_on = self.paid_on

        document: dict[str, Any] | None | Unset
        if isinstance(self.document, Unset):
            document = UNSET
        elif isinstance(self.document, EndUserLedgerEntryDocumentType0):
            document = self.document.to_dict()
        else:
            document = self.document


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "date": date,
            "type": type_,
            "direction": direction,
            "debit": debit,
            "credit": credit,
            "balance": balance,
        })
        if reference is not UNSET:
            field_dict["reference"] = reference
        if description is not UNSET:
            field_dict["description"] = description
        if amount_ex_gst is not UNSET:
            field_dict["amountExGst"] = amount_ex_gst
        if amount_gst is not UNSET:
            field_dict["amountGst"] = amount_gst
        if amount_inc_gst is not UNSET:
            field_dict["amountIncGst"] = amount_inc_gst
        if paid_on is not UNSET:
            field_dict["paidOn"] = paid_on
        if document is not UNSET:
            field_dict["document"] = document

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.end_user_ledger_entry_document_type_0 import EndUserLedgerEntryDocumentType0 # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        date = datetime.date.fromisoformat(d.pop("date"))




        type_ = check_end_user_ledger_entry_type(d.pop("type"))




        direction = check_end_user_ledger_entry_direction(d.pop("direction"))




        debit = d.pop("debit")

        credit = d.pop("credit")

        balance = d.pop("balance")

        def _parse_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reference = _parse_reference(d.pop("reference", UNSET))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        amount_ex_gst = d.pop("amountExGst", UNSET)

        amount_gst = d.pop("amountGst", UNSET)

        amount_inc_gst = d.pop("amountIncGst", UNSET)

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


        def _parse_document(data: object) -> EndUserLedgerEntryDocumentType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                document_type_0 = EndUserLedgerEntryDocumentType0.from_dict(data)



                return document_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserLedgerEntryDocumentType0 | None | Unset, data)

        document = _parse_document(d.pop("document", UNSET))


        end_user_ledger_entry = cls(
            id=id,
            date=date,
            type_=type_,
            direction=direction,
            debit=debit,
            credit=credit,
            balance=balance,
            reference=reference,
            description=description,
            amount_ex_gst=amount_ex_gst,
            amount_gst=amount_gst,
            amount_inc_gst=amount_inc_gst,
            paid_on=paid_on,
            document=document,
        )


        end_user_ledger_entry.additional_properties = d
        return end_user_ledger_entry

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
