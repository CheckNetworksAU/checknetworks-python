from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.retail_credit_note_status import check_retail_credit_note_status
from ..models.retail_credit_note_status import RetailCreditNoteStatus
from ..models.retail_credit_note_type import check_retail_credit_note_type
from ..models.retail_credit_note_type import RetailCreditNoteType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.retail_credit_note_lines_item import RetailCreditNoteLinesItem





T = TypeVar("T", bound="RetailCreditNote")



@_attrs_define
class RetailCreditNote:
    """ A credit note you issued to one of your end users, the only correction to one of their invoices. Money is a decimal
    dollar string.

        Attributes:
            id (str):  Example: 01jd3z8b2c4d6f8g0h2j4k6m8n.
            type_ (RetailCreditNoteType):
            credit_note_number (str):  Example: RCN-000031.
            end_user (str):  Example: 482113.
            status (RetailCreditNoteStatus):
            total_ex_gst (str):
            total_gst (str):
            total_inc_gst (str):  Example: 10.00.
            currency (str):  Example: AUD.
            brand (None | Unset | UUID): The brand it belongs to, by its id from `GET /brands`. Null when it belongs to no
                brand. Example: 0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10.
            reason (None | str | Unset):
            invoice_id (None | str | Unset): The end-user invoice it corrects.
            invoice_number (None | str | Unset):
            issued_at (datetime.datetime | None | Unset):
            lines (list[RetailCreditNoteLinesItem] | Unset): On the single credit note only.
     """

    id: str
    type_: RetailCreditNoteType
    credit_note_number: str
    end_user: str
    status: RetailCreditNoteStatus
    total_ex_gst: str
    total_gst: str
    total_inc_gst: str
    currency: str
    brand: None | Unset | UUID = UNSET
    reason: None | str | Unset = UNSET
    invoice_id: None | str | Unset = UNSET
    invoice_number: None | str | Unset = UNSET
    issued_at: datetime.datetime | None | Unset = UNSET
    lines: list[RetailCreditNoteLinesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.retail_credit_note_lines_item import RetailCreditNoteLinesItem # noqa: PLC0415
        id = self.id

        type_: str = self.type_

        credit_note_number = self.credit_note_number

        end_user = self.end_user

        status: str = self.status

        total_ex_gst = self.total_ex_gst

        total_gst = self.total_gst

        total_inc_gst = self.total_inc_gst

        currency = self.currency

        brand: None | str | Unset
        if isinstance(self.brand, Unset):
            brand = UNSET
        elif isinstance(self.brand, UUID):
            brand = str(self.brand)
        else:
            brand = self.brand

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        invoice_id: None | str | Unset
        if isinstance(self.invoice_id, Unset):
            invoice_id = UNSET
        else:
            invoice_id = self.invoice_id

        invoice_number: None | str | Unset
        if isinstance(self.invoice_number, Unset):
            invoice_number = UNSET
        else:
            invoice_number = self.invoice_number

        issued_at: None | str | Unset
        if isinstance(self.issued_at, Unset):
            issued_at = UNSET
        elif isinstance(self.issued_at, datetime.datetime):
            issued_at = self.issued_at.isoformat()
        else:
            issued_at = self.issued_at

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "type": type_,
            "creditNoteNumber": credit_note_number,
            "endUser": end_user,
            "status": status,
            "totalExGst": total_ex_gst,
            "totalGst": total_gst,
            "totalIncGst": total_inc_gst,
            "currency": currency,
        })
        if brand is not UNSET:
            field_dict["brand"] = brand
        if reason is not UNSET:
            field_dict["reason"] = reason
        if invoice_id is not UNSET:
            field_dict["invoiceId"] = invoice_id
        if invoice_number is not UNSET:
            field_dict["invoiceNumber"] = invoice_number
        if issued_at is not UNSET:
            field_dict["issuedAt"] = issued_at
        if lines is not UNSET:
            field_dict["lines"] = lines

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.retail_credit_note_lines_item import RetailCreditNoteLinesItem # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        type_ = check_retail_credit_note_type(d.pop("type"))




        credit_note_number = d.pop("creditNoteNumber")

        end_user = d.pop("endUser")

        status = check_retail_credit_note_status(d.pop("status"))




        total_ex_gst = d.pop("totalExGst")

        total_gst = d.pop("totalGst")

        total_inc_gst = d.pop("totalIncGst")

        currency = d.pop("currency")

        def _parse_brand(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_brand_id_type_0 = UUID(data)



                return componentsschemas_brand_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        brand = _parse_brand(d.pop("brand", UNSET))


        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        def _parse_invoice_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_id = _parse_invoice_id(d.pop("invoiceId", UNSET))


        def _parse_invoice_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_number = _parse_invoice_number(d.pop("invoiceNumber", UNSET))


        def _parse_issued_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                issued_at_type_0 = datetime.datetime.fromisoformat(data)



                return issued_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        issued_at = _parse_issued_at(d.pop("issuedAt", UNSET))


        _lines = d.pop("lines", UNSET)
        lines: list[RetailCreditNoteLinesItem] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = RetailCreditNoteLinesItem.from_dict(lines_item_data)



                lines.append(lines_item)


        retail_credit_note = cls(
            id=id,
            type_=type_,
            credit_note_number=credit_note_number,
            end_user=end_user,
            status=status,
            total_ex_gst=total_ex_gst,
            total_gst=total_gst,
            total_inc_gst=total_inc_gst,
            currency=currency,
            brand=brand,
            reason=reason,
            invoice_id=invoice_id,
            invoice_number=invoice_number,
            issued_at=issued_at,
            lines=lines,
        )


        retail_credit_note.additional_properties = d
        return retail_credit_note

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
