from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.list_end_user_invoice_approvals_response_200_results_item_advance_bill_type_1 import check_list_end_user_invoice_approvals_response_200_results_item_advance_bill_type_1
from ..models.list_end_user_invoice_approvals_response_200_results_item_advance_bill_type_1 import ListEndUserInvoiceApprovalsResponse200ResultsItemAdvanceBillType1
from ..models.list_end_user_invoice_approvals_response_200_results_item_advance_bill_type_2_type_1 import check_list_end_user_invoice_approvals_response_200_results_item_advance_bill_type_2_type_1
from ..models.list_end_user_invoice_approvals_response_200_results_item_advance_bill_type_2_type_1 import ListEndUserInvoiceApprovalsResponse200ResultsItemAdvanceBillType2Type1
from ..models.list_end_user_invoice_approvals_response_200_results_item_advance_bill_type_3_type_1 import check_list_end_user_invoice_approvals_response_200_results_item_advance_bill_type_3_type_1
from ..models.list_end_user_invoice_approvals_response_200_results_item_advance_bill_type_3_type_1 import ListEndUserInvoiceApprovalsResponse200ResultsItemAdvanceBillType3Type1
from ..models.list_end_user_invoice_approvals_response_200_results_item_missing_details_item import check_list_end_user_invoice_approvals_response_200_results_item_missing_details_item
from ..models.list_end_user_invoice_approvals_response_200_results_item_missing_details_item import ListEndUserInvoiceApprovalsResponse200ResultsItemMissingDetailsItem
from ..models.list_end_user_invoice_approvals_response_200_results_item_status import check_list_end_user_invoice_approvals_response_200_results_item_status
from ..models.list_end_user_invoice_approvals_response_200_results_item_status import ListEndUserInvoiceApprovalsResponse200ResultsItemStatus
from ..models.list_end_user_invoice_approvals_response_200_results_item_type import check_list_end_user_invoice_approvals_response_200_results_item_type
from ..models.list_end_user_invoice_approvals_response_200_results_item_type import ListEndUserInvoiceApprovalsResponse200ResultsItemType
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="ListEndUserInvoiceApprovalsResponse200ResultsItem")



@_attrs_define
class ListEndUserInvoiceApprovalsResponse200ResultsItem:
    """ 
        Attributes:
            id (str | Unset):
            type_ (ListEndUserInvoiceApprovalsResponse200ResultsItemType | Unset):
            invoice_number (None | str | Unset):
            end_user (str | Unset):
            end_user_name (None | str | Unset):
            status (ListEndUserInvoiceApprovalsResponse200ResultsItemStatus | Unset):
            final (bool | Unset):
            advance_bill (ListEndUserInvoiceApprovalsResponse200ResultsItemAdvanceBillType1 |
                ListEndUserInvoiceApprovalsResponse200ResultsItemAdvanceBillType2Type1 |
                ListEndUserInvoiceApprovalsResponse200ResultsItemAdvanceBillType3Type1 | None | Unset): Set on a bill for fees
                in advance only, as on the invoice itself.
            period_start (datetime.date | None | Unset):
            period_end (datetime.date | None | Unset):
            held_at (datetime.datetime | None | Unset):
            reason (None | str | Unset):
            unpriced (list[str] | Unset): What had no price. Empty once you have released the invoice as it stands.
            missing_details (list[ListEndUserInvoiceApprovalsResponse200ResultsItemMissingDetailsItem] | Unset): The details
                of yours that every bill must carry and you have not set: your ABN or ACN (`registration`), a payment method
                with no fee (`feeFreeMethod`), a phone number for billing questions (`billingPhone`) and the web address of your
                payment assistance policy (`assistancePolicy`). `brandApproval` is ours: we have not approved the end user's
                brand yet.
            total_ex_gst (str | Unset):
            total_gst (str | Unset):
            total_inc_gst (str | Unset):
            currency (str | Unset):
     """

    id: str | Unset = UNSET
    type_: ListEndUserInvoiceApprovalsResponse200ResultsItemType | Unset = UNSET
    invoice_number: None | str | Unset = UNSET
    end_user: str | Unset = UNSET
    end_user_name: None | str | Unset = UNSET
    status: ListEndUserInvoiceApprovalsResponse200ResultsItemStatus | Unset = UNSET
    final: bool | Unset = UNSET
    advance_bill: ListEndUserInvoiceApprovalsResponse200ResultsItemAdvanceBillType1 | ListEndUserInvoiceApprovalsResponse200ResultsItemAdvanceBillType2Type1 | ListEndUserInvoiceApprovalsResponse200ResultsItemAdvanceBillType3Type1 | None | Unset = UNSET
    period_start: datetime.date | None | Unset = UNSET
    period_end: datetime.date | None | Unset = UNSET
    held_at: datetime.datetime | None | Unset = UNSET
    reason: None | str | Unset = UNSET
    unpriced: list[str] | Unset = UNSET
    missing_details: list[ListEndUserInvoiceApprovalsResponse200ResultsItemMissingDetailsItem] | Unset = UNSET
    total_ex_gst: str | Unset = UNSET
    total_gst: str | Unset = UNSET
    total_inc_gst: str | Unset = UNSET
    currency: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        invoice_number: None | str | Unset
        if isinstance(self.invoice_number, Unset):
            invoice_number = UNSET
        else:
            invoice_number = self.invoice_number

        end_user = self.end_user

        end_user_name: None | str | Unset
        if isinstance(self.end_user_name, Unset):
            end_user_name = UNSET
        else:
            end_user_name = self.end_user_name

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        final = self.final

        advance_bill: None | str | Unset
        if isinstance(self.advance_bill, Unset):
            advance_bill = UNSET
        elif isinstance(self.advance_bill, str):
            advance_bill = self.advance_bill
        elif isinstance(self.advance_bill, str):
            advance_bill = self.advance_bill
        elif isinstance(self.advance_bill, str):
            advance_bill = self.advance_bill
        else:
            advance_bill = self.advance_bill

        period_start: None | str | Unset
        if isinstance(self.period_start, Unset):
            period_start = UNSET
        elif isinstance(self.period_start, datetime.date):
            period_start = self.period_start.isoformat()
        else:
            period_start = self.period_start

        period_end: None | str | Unset
        if isinstance(self.period_end, Unset):
            period_end = UNSET
        elif isinstance(self.period_end, datetime.date):
            period_end = self.period_end.isoformat()
        else:
            period_end = self.period_end

        held_at: None | str | Unset
        if isinstance(self.held_at, Unset):
            held_at = UNSET
        elif isinstance(self.held_at, datetime.datetime):
            held_at = self.held_at.isoformat()
        else:
            held_at = self.held_at

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        unpriced: list[str] | Unset = UNSET
        if not isinstance(self.unpriced, Unset):
            unpriced = self.unpriced



        missing_details: list[str] | Unset = UNSET
        if not isinstance(self.missing_details, Unset):
            missing_details = []
            for missing_details_item_data in self.missing_details:
                missing_details_item: str = missing_details_item_data
                missing_details.append(missing_details_item)



        total_ex_gst = self.total_ex_gst

        total_gst = self.total_gst

        total_inc_gst = self.total_inc_gst

        currency = self.currency


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if type_ is not UNSET:
            field_dict["type"] = type_
        if invoice_number is not UNSET:
            field_dict["invoiceNumber"] = invoice_number
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if end_user_name is not UNSET:
            field_dict["endUserName"] = end_user_name
        if status is not UNSET:
            field_dict["status"] = status
        if final is not UNSET:
            field_dict["final"] = final
        if advance_bill is not UNSET:
            field_dict["advanceBill"] = advance_bill
        if period_start is not UNSET:
            field_dict["periodStart"] = period_start
        if period_end is not UNSET:
            field_dict["periodEnd"] = period_end
        if held_at is not UNSET:
            field_dict["heldAt"] = held_at
        if reason is not UNSET:
            field_dict["reason"] = reason
        if unpriced is not UNSET:
            field_dict["unpriced"] = unpriced
        if missing_details is not UNSET:
            field_dict["missingDetails"] = missing_details
        if total_ex_gst is not UNSET:
            field_dict["totalExGst"] = total_ex_gst
        if total_gst is not UNSET:
            field_dict["totalGst"] = total_gst
        if total_inc_gst is not UNSET:
            field_dict["totalIncGst"] = total_inc_gst
        if currency is not UNSET:
            field_dict["currency"] = currency

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: ListEndUserInvoiceApprovalsResponse200ResultsItemType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_list_end_user_invoice_approvals_response_200_results_item_type(_type_)




        def _parse_invoice_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_number = _parse_invoice_number(d.pop("invoiceNumber", UNSET))


        end_user = d.pop("endUser", UNSET)

        def _parse_end_user_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user_name = _parse_end_user_name(d.pop("endUserName", UNSET))


        _status = d.pop("status", UNSET)
        status: ListEndUserInvoiceApprovalsResponse200ResultsItemStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_list_end_user_invoice_approvals_response_200_results_item_status(_status)




        final = d.pop("final", UNSET)

        def _parse_advance_bill(data: object) -> ListEndUserInvoiceApprovalsResponse200ResultsItemAdvanceBillType1 | ListEndUserInvoiceApprovalsResponse200ResultsItemAdvanceBillType2Type1 | ListEndUserInvoiceApprovalsResponse200ResultsItemAdvanceBillType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                advance_bill_type_1 = check_list_end_user_invoice_approvals_response_200_results_item_advance_bill_type_1(data)



                return advance_bill_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                advance_bill_type_2_type_1 = check_list_end_user_invoice_approvals_response_200_results_item_advance_bill_type_2_type_1(data)



                return advance_bill_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                advance_bill_type_3_type_1 = check_list_end_user_invoice_approvals_response_200_results_item_advance_bill_type_3_type_1(data)



                return advance_bill_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListEndUserInvoiceApprovalsResponse200ResultsItemAdvanceBillType1 | ListEndUserInvoiceApprovalsResponse200ResultsItemAdvanceBillType2Type1 | ListEndUserInvoiceApprovalsResponse200ResultsItemAdvanceBillType3Type1 | None | Unset, data)

        advance_bill = _parse_advance_bill(d.pop("advanceBill", UNSET))


        def _parse_period_start(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                period_start_type_0 = datetime.date.fromisoformat(data)



                return period_start_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        period_start = _parse_period_start(d.pop("periodStart", UNSET))


        def _parse_period_end(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                period_end_type_0 = datetime.date.fromisoformat(data)



                return period_end_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        period_end = _parse_period_end(d.pop("periodEnd", UNSET))


        def _parse_held_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                held_at_type_0 = datetime.datetime.fromisoformat(data)



                return held_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        held_at = _parse_held_at(d.pop("heldAt", UNSET))


        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        unpriced = cast(list[str], d.pop("unpriced", UNSET))


        _missing_details = d.pop("missingDetails", UNSET)
        missing_details: list[ListEndUserInvoiceApprovalsResponse200ResultsItemMissingDetailsItem] | Unset = UNSET
        if _missing_details is not UNSET:
            missing_details = []
            for missing_details_item_data in _missing_details:
                missing_details_item = check_list_end_user_invoice_approvals_response_200_results_item_missing_details_item(missing_details_item_data)



                missing_details.append(missing_details_item)


        total_ex_gst = d.pop("totalExGst", UNSET)

        total_gst = d.pop("totalGst", UNSET)

        total_inc_gst = d.pop("totalIncGst", UNSET)

        currency = d.pop("currency", UNSET)

        list_end_user_invoice_approvals_response_200_results_item = cls(
            id=id,
            type_=type_,
            invoice_number=invoice_number,
            end_user=end_user,
            end_user_name=end_user_name,
            status=status,
            final=final,
            advance_bill=advance_bill,
            period_start=period_start,
            period_end=period_end,
            held_at=held_at,
            reason=reason,
            unpriced=unpriced,
            missing_details=missing_details,
            total_ex_gst=total_ex_gst,
            total_gst=total_gst,
            total_inc_gst=total_inc_gst,
            currency=currency,
        )


        list_end_user_invoice_approvals_response_200_results_item.additional_properties = d
        return list_end_user_invoice_approvals_response_200_results_item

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
