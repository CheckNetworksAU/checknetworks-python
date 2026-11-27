from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.list_credit_notes_response_200_results_item_status import check_list_credit_notes_response_200_results_item_status
from ..models.list_credit_notes_response_200_results_item_status import ListCreditNotesResponse200ResultsItemStatus
from ..models.list_credit_notes_response_200_results_item_type import check_list_credit_notes_response_200_results_item_type
from ..models.list_credit_notes_response_200_results_item_type import ListCreditNotesResponse200ResultsItemType
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="ListCreditNotesResponse200ResultsItem")



@_attrs_define
class ListCreditNotesResponse200ResultsItem:
    """ 
        Attributes:
            id (str | Unset): The credit note's id, as `GET /account/credit-notes/{creditNoteId}` takes it. Opaque: compare
                it, never parse it. Example: 01jd3z8b2c4d6f8g0h2j4k6m8n.
            created_at (datetime.datetime | None | Unset): When the credit note was created, in UTC.
            updated_at (datetime.datetime | None | Unset): When the credit note last changed, in UTC.
            type_ (ListCreditNotesResponse200ResultsItemType | Unset): Always `credit_note`. An explicit discriminator so
                you can tell this row apart from an invoice row (which carries `type: invoice`) without tracking which endpoint
                it came from — `total` is an unsigned magnitude on both, so subtract credit-note totals rather than add them
                when computing an AR position.
            credit_note_number (str | Unset):  Example: CN-000045.
            status (ListCreditNotesResponse200ResultsItemStatus | Unset):
            total (str | Unset): Credit-note total in dollars (inc. GST), as a decimal string. Deprecated: read
                `totalIncGst`. Example: 12.50.
            total_ex_gst (str | Unset):  Example: 11.36.
            total_gst (str | Unset):  Example: 1.14.
            total_inc_gst (str | Unset):  Example: 12.50.
            currency (str | Unset): The currency of the credit-note amounts. Example: AUD.
            reason (None | str | Unset): The reason the credit note was issued, if recorded.
            invoice_number (None | str | Unset): The number of the invoice this credit note corrects, if linked. Example:
                INV-000123.
            issued_at (datetime.datetime | Unset):
     """

    id: str | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    type_: ListCreditNotesResponse200ResultsItemType | Unset = UNSET
    credit_note_number: str | Unset = UNSET
    status: ListCreditNotesResponse200ResultsItemStatus | Unset = UNSET
    total: str | Unset = UNSET
    total_ex_gst: str | Unset = UNSET
    total_gst: str | Unset = UNSET
    total_inc_gst: str | Unset = UNSET
    currency: str | Unset = UNSET
    reason: None | str | Unset = UNSET
    invoice_number: None | str | Unset = UNSET
    issued_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        credit_note_number = self.credit_note_number

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        total = self.total

        total_ex_gst = self.total_ex_gst

        total_gst = self.total_gst

        total_inc_gst = self.total_inc_gst

        currency = self.currency

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        invoice_number: None | str | Unset
        if isinstance(self.invoice_number, Unset):
            invoice_number = UNSET
        else:
            invoice_number = self.invoice_number

        issued_at: str | Unset = UNSET
        if not isinstance(self.issued_at, Unset):
            issued_at = self.issued_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if type_ is not UNSET:
            field_dict["type"] = type_
        if credit_note_number is not UNSET:
            field_dict["creditNoteNumber"] = credit_note_number
        if status is not UNSET:
            field_dict["status"] = status
        if total is not UNSET:
            field_dict["total"] = total
        if total_ex_gst is not UNSET:
            field_dict["totalExGst"] = total_ex_gst
        if total_gst is not UNSET:
            field_dict["totalGst"] = total_gst
        if total_inc_gst is not UNSET:
            field_dict["totalIncGst"] = total_inc_gst
        if currency is not UNSET:
            field_dict["currency"] = currency
        if reason is not UNSET:
            field_dict["reason"] = reason
        if invoice_number is not UNSET:
            field_dict["invoiceNumber"] = invoice_number
        if issued_at is not UNSET:
            field_dict["issuedAt"] = issued_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("createdAt", UNSET))


        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))


        _type_ = d.pop("type", UNSET)
        type_: ListCreditNotesResponse200ResultsItemType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_list_credit_notes_response_200_results_item_type(_type_)




        credit_note_number = d.pop("creditNoteNumber", UNSET)

        _status = d.pop("status", UNSET)
        status: ListCreditNotesResponse200ResultsItemStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_list_credit_notes_response_200_results_item_status(_status)




        total = d.pop("total", UNSET)

        total_ex_gst = d.pop("totalExGst", UNSET)

        total_gst = d.pop("totalGst", UNSET)

        total_inc_gst = d.pop("totalIncGst", UNSET)

        currency = d.pop("currency", UNSET)

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        def _parse_invoice_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_number = _parse_invoice_number(d.pop("invoiceNumber", UNSET))


        _issued_at = d.pop("issuedAt", UNSET)
        issued_at: datetime.datetime | Unset
        if isinstance(_issued_at,  Unset):
            issued_at = UNSET
        else:
            issued_at = datetime.datetime.fromisoformat(_issued_at)




        list_credit_notes_response_200_results_item = cls(
            id=id,
            created_at=created_at,
            updated_at=updated_at,
            type_=type_,
            credit_note_number=credit_note_number,
            status=status,
            total=total,
            total_ex_gst=total_ex_gst,
            total_gst=total_gst,
            total_inc_gst=total_inc_gst,
            currency=currency,
            reason=reason,
            invoice_number=invoice_number,
            issued_at=issued_at,
        )


        list_credit_notes_response_200_results_item.additional_properties = d
        return list_credit_notes_response_200_results_item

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
