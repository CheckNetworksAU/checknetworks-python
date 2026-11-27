from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="PartnerCommissionClawback")



@_attrs_define
class PartnerCommissionClawback:
    """ Commission taken back because revenue it was paid on was reversed. That is a credit note, a write-off or a
    dishonoured payment. It comes off the partner's next runs until `remaining` is zero.

        Attributes:
            id (UUID | Unset): The clawback's public id.
            partner_id (None | str | Unset):
            partner_name (None | str | Unset):
            reason (str | Unset):
            invoice_number (None | str | Unset):
            source_run_id (None | Unset | UUID): The run that paid the commission now taken back, by its public id.
            source_month (None | str | Unset):  Example: 2026-08.
            rate_percent (str | Unset):
            clawback_ex_gst (str | Unset):
            clawback_gst (str | Unset):
            clawback_inc_gst (str | Unset):
            remaining_ex_gst (str | Unset): What is still to come off.
            remaining_gst (str | Unset):
            remaining_inc_gst (str | Unset):
            currency (str | Unset):
            occurred_at (datetime.datetime | None | Unset):
     """

    id: UUID | Unset = UNSET
    partner_id: None | str | Unset = UNSET
    partner_name: None | str | Unset = UNSET
    reason: str | Unset = UNSET
    invoice_number: None | str | Unset = UNSET
    source_run_id: None | Unset | UUID = UNSET
    source_month: None | str | Unset = UNSET
    rate_percent: str | Unset = UNSET
    clawback_ex_gst: str | Unset = UNSET
    clawback_gst: str | Unset = UNSET
    clawback_inc_gst: str | Unset = UNSET
    remaining_ex_gst: str | Unset = UNSET
    remaining_gst: str | Unset = UNSET
    remaining_inc_gst: str | Unset = UNSET
    currency: str | Unset = UNSET
    occurred_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        partner_id: None | str | Unset
        if isinstance(self.partner_id, Unset):
            partner_id = UNSET
        else:
            partner_id = self.partner_id

        partner_name: None | str | Unset
        if isinstance(self.partner_name, Unset):
            partner_name = UNSET
        else:
            partner_name = self.partner_name

        reason = self.reason

        invoice_number: None | str | Unset
        if isinstance(self.invoice_number, Unset):
            invoice_number = UNSET
        else:
            invoice_number = self.invoice_number

        source_run_id: None | str | Unset
        if isinstance(self.source_run_id, Unset):
            source_run_id = UNSET
        elif isinstance(self.source_run_id, UUID):
            source_run_id = str(self.source_run_id)
        else:
            source_run_id = self.source_run_id

        source_month: None | str | Unset
        if isinstance(self.source_month, Unset):
            source_month = UNSET
        else:
            source_month = self.source_month

        rate_percent = self.rate_percent

        clawback_ex_gst = self.clawback_ex_gst

        clawback_gst = self.clawback_gst

        clawback_inc_gst = self.clawback_inc_gst

        remaining_ex_gst = self.remaining_ex_gst

        remaining_gst = self.remaining_gst

        remaining_inc_gst = self.remaining_inc_gst

        currency = self.currency

        occurred_at: None | str | Unset
        if isinstance(self.occurred_at, Unset):
            occurred_at = UNSET
        elif isinstance(self.occurred_at, datetime.datetime):
            occurred_at = self.occurred_at.isoformat()
        else:
            occurred_at = self.occurred_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if partner_id is not UNSET:
            field_dict["partnerId"] = partner_id
        if partner_name is not UNSET:
            field_dict["partnerName"] = partner_name
        if reason is not UNSET:
            field_dict["reason"] = reason
        if invoice_number is not UNSET:
            field_dict["invoiceNumber"] = invoice_number
        if source_run_id is not UNSET:
            field_dict["sourceRunId"] = source_run_id
        if source_month is not UNSET:
            field_dict["sourceMonth"] = source_month
        if rate_percent is not UNSET:
            field_dict["ratePercent"] = rate_percent
        if clawback_ex_gst is not UNSET:
            field_dict["clawbackExGst"] = clawback_ex_gst
        if clawback_gst is not UNSET:
            field_dict["clawbackGst"] = clawback_gst
        if clawback_inc_gst is not UNSET:
            field_dict["clawbackIncGst"] = clawback_inc_gst
        if remaining_ex_gst is not UNSET:
            field_dict["remainingExGst"] = remaining_ex_gst
        if remaining_gst is not UNSET:
            field_dict["remainingGst"] = remaining_gst
        if remaining_inc_gst is not UNSET:
            field_dict["remainingIncGst"] = remaining_inc_gst
        if currency is not UNSET:
            field_dict["currency"] = currency
        if occurred_at is not UNSET:
            field_dict["occurredAt"] = occurred_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_partner_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        partner_id = _parse_partner_id(d.pop("partnerId", UNSET))


        def _parse_partner_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        partner_name = _parse_partner_name(d.pop("partnerName", UNSET))


        reason = d.pop("reason", UNSET)

        def _parse_invoice_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_number = _parse_invoice_number(d.pop("invoiceNumber", UNSET))


        def _parse_source_run_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_run_id_type_0 = UUID(data)



                return source_run_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        source_run_id = _parse_source_run_id(d.pop("sourceRunId", UNSET))


        def _parse_source_month(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_month = _parse_source_month(d.pop("sourceMonth", UNSET))


        rate_percent = d.pop("ratePercent", UNSET)

        clawback_ex_gst = d.pop("clawbackExGst", UNSET)

        clawback_gst = d.pop("clawbackGst", UNSET)

        clawback_inc_gst = d.pop("clawbackIncGst", UNSET)

        remaining_ex_gst = d.pop("remainingExGst", UNSET)

        remaining_gst = d.pop("remainingGst", UNSET)

        remaining_inc_gst = d.pop("remainingIncGst", UNSET)

        currency = d.pop("currency", UNSET)

        def _parse_occurred_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                occurred_at_type_0 = datetime.datetime.fromisoformat(data)



                return occurred_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        occurred_at = _parse_occurred_at(d.pop("occurredAt", UNSET))


        partner_commission_clawback = cls(
            id=id,
            partner_id=partner_id,
            partner_name=partner_name,
            reason=reason,
            invoice_number=invoice_number,
            source_run_id=source_run_id,
            source_month=source_month,
            rate_percent=rate_percent,
            clawback_ex_gst=clawback_ex_gst,
            clawback_gst=clawback_gst,
            clawback_inc_gst=clawback_inc_gst,
            remaining_ex_gst=remaining_ex_gst,
            remaining_gst=remaining_gst,
            remaining_inc_gst=remaining_inc_gst,
            currency=currency,
            occurred_at=occurred_at,
        )


        partner_commission_clawback.additional_properties = d
        return partner_commission_clawback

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
