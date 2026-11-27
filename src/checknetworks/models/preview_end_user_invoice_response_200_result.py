from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.preview_end_user_invoice_response_200_result_status import check_preview_end_user_invoice_response_200_result_status
from ..models.preview_end_user_invoice_response_200_result_status import PreviewEndUserInvoiceResponse200ResultStatus
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.preview_end_user_invoice_response_200_result_lines_item import PreviewEndUserInvoiceResponse200ResultLinesItem





T = TypeVar("T", bound="PreviewEndUserInvoiceResponse200Result")



@_attrs_define
class PreviewEndUserInvoiceResponse200Result:
    """ 
        Attributes:
            end_user (str | Unset):
            status (PreviewEndUserInvoiceResponse200ResultStatus | Unset):
            period_start (datetime.date | Unset):
            period_end (datetime.date | Unset):
            usage_to (datetime.date | Unset):
            note (str | Unset):
            held (bool | Unset):
            unpriced (list[str] | Unset):
            warnings (list[str] | Unset):
            total_ex_gst (str | Unset):
            total_gst (str | Unset):
            total_inc_gst (str | Unset):
            currency (str | Unset):
            lines (list[PreviewEndUserInvoiceResponse200ResultLinesItem] | Unset):
     """

    end_user: str | Unset = UNSET
    status: PreviewEndUserInvoiceResponse200ResultStatus | Unset = UNSET
    period_start: datetime.date | Unset = UNSET
    period_end: datetime.date | Unset = UNSET
    usage_to: datetime.date | Unset = UNSET
    note: str | Unset = UNSET
    held: bool | Unset = UNSET
    unpriced: list[str] | Unset = UNSET
    warnings: list[str] | Unset = UNSET
    total_ex_gst: str | Unset = UNSET
    total_gst: str | Unset = UNSET
    total_inc_gst: str | Unset = UNSET
    currency: str | Unset = UNSET
    lines: list[PreviewEndUserInvoiceResponse200ResultLinesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.preview_end_user_invoice_response_200_result_lines_item import PreviewEndUserInvoiceResponse200ResultLinesItem # noqa: PLC0415
        end_user = self.end_user

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        period_start: str | Unset = UNSET
        if not isinstance(self.period_start, Unset):
            period_start = self.period_start.isoformat()

        period_end: str | Unset = UNSET
        if not isinstance(self.period_end, Unset):
            period_end = self.period_end.isoformat()

        usage_to: str | Unset = UNSET
        if not isinstance(self.usage_to, Unset):
            usage_to = self.usage_to.isoformat()

        note = self.note

        held = self.held

        unpriced: list[str] | Unset = UNSET
        if not isinstance(self.unpriced, Unset):
            unpriced = self.unpriced



        warnings: list[str] | Unset = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = self.warnings



        total_ex_gst = self.total_ex_gst

        total_gst = self.total_gst

        total_inc_gst = self.total_inc_gst

        currency = self.currency

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if status is not UNSET:
            field_dict["status"] = status
        if period_start is not UNSET:
            field_dict["periodStart"] = period_start
        if period_end is not UNSET:
            field_dict["periodEnd"] = period_end
        if usage_to is not UNSET:
            field_dict["usageTo"] = usage_to
        if note is not UNSET:
            field_dict["note"] = note
        if held is not UNSET:
            field_dict["held"] = held
        if unpriced is not UNSET:
            field_dict["unpriced"] = unpriced
        if warnings is not UNSET:
            field_dict["warnings"] = warnings
        if total_ex_gst is not UNSET:
            field_dict["totalExGst"] = total_ex_gst
        if total_gst is not UNSET:
            field_dict["totalGst"] = total_gst
        if total_inc_gst is not UNSET:
            field_dict["totalIncGst"] = total_inc_gst
        if currency is not UNSET:
            field_dict["currency"] = currency
        if lines is not UNSET:
            field_dict["lines"] = lines

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.preview_end_user_invoice_response_200_result_lines_item import PreviewEndUserInvoiceResponse200ResultLinesItem # noqa: PLC0415
        d = dict(src_dict)
        end_user = d.pop("endUser", UNSET)

        _status = d.pop("status", UNSET)
        status: PreviewEndUserInvoiceResponse200ResultStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_preview_end_user_invoice_response_200_result_status(_status)




        _period_start = d.pop("periodStart", UNSET)
        period_start: datetime.date | Unset
        if isinstance(_period_start,  Unset):
            period_start = UNSET
        else:
            period_start = datetime.date.fromisoformat(_period_start)




        _period_end = d.pop("periodEnd", UNSET)
        period_end: datetime.date | Unset
        if isinstance(_period_end,  Unset):
            period_end = UNSET
        else:
            period_end = datetime.date.fromisoformat(_period_end)




        _usage_to = d.pop("usageTo", UNSET)
        usage_to: datetime.date | Unset
        if isinstance(_usage_to,  Unset):
            usage_to = UNSET
        else:
            usage_to = datetime.date.fromisoformat(_usage_to)




        note = d.pop("note", UNSET)

        held = d.pop("held", UNSET)

        unpriced = cast(list[str], d.pop("unpriced", UNSET))


        warnings = cast(list[str], d.pop("warnings", UNSET))


        total_ex_gst = d.pop("totalExGst", UNSET)

        total_gst = d.pop("totalGst", UNSET)

        total_inc_gst = d.pop("totalIncGst", UNSET)

        currency = d.pop("currency", UNSET)

        _lines = d.pop("lines", UNSET)
        lines: list[PreviewEndUserInvoiceResponse200ResultLinesItem] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = PreviewEndUserInvoiceResponse200ResultLinesItem.from_dict(lines_item_data)



                lines.append(lines_item)


        preview_end_user_invoice_response_200_result = cls(
            end_user=end_user,
            status=status,
            period_start=period_start,
            period_end=period_end,
            usage_to=usage_to,
            note=note,
            held=held,
            unpriced=unpriced,
            warnings=warnings,
            total_ex_gst=total_ex_gst,
            total_gst=total_gst,
            total_inc_gst=total_inc_gst,
            currency=currency,
            lines=lines,
        )


        preview_end_user_invoice_response_200_result.additional_properties = d
        return preview_end_user_invoice_response_200_result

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
