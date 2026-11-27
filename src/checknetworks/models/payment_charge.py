from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.payment_charge_method_type import check_payment_charge_method_type
from ..models.payment_charge_method_type import PaymentChargeMethodType
from ..models.payment_charge_status import check_payment_charge_status
from ..models.payment_charge_status import PaymentChargeStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="PaymentCharge")



@_attrs_define
class PaymentCharge:
    """ A card or direct debit charge we started on your account, from autopay or Pay Now in the portal. While `inFlight`,
    it has not reached your balance yet: do not pay the same invoice again.

        Attributes:
            id (UUID | Unset): The charge's public id.
            invoice_id (None | str | Unset): The invoice the charge pays, when it pays one.
            invoice_number (None | str | Unset):
            method_type (PaymentChargeMethodType | Unset):
            method_label (None | str | Unset): The stored method as the portal names it. Example: Visa ending 4242.
            amount (str | Unset): The charge, with GST like the invoice it pays. Example: 110.00.
            currency (str | Unset):  Example: AUD.
            status (PaymentChargeStatus | Unset): `initiated` and `pending` are in flight. `succeeded` moves to List
                Payments once it settles. `errored` means the provider's answer was lost; the charge is retried with the same
                key, so it cannot be taken twice.
            in_flight (bool | Unset):
            started_at (datetime.datetime | None | Unset):
            updated_at (datetime.datetime | None | Unset):
     """

    id: UUID | Unset = UNSET
    invoice_id: None | str | Unset = UNSET
    invoice_number: None | str | Unset = UNSET
    method_type: PaymentChargeMethodType | Unset = UNSET
    method_label: None | str | Unset = UNSET
    amount: str | Unset = UNSET
    currency: str | Unset = UNSET
    status: PaymentChargeStatus | Unset = UNSET
    in_flight: bool | Unset = UNSET
    started_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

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

        method_type: str | Unset = UNSET
        if not isinstance(self.method_type, Unset):
            method_type = self.method_type


        method_label: None | str | Unset
        if isinstance(self.method_label, Unset):
            method_label = UNSET
        else:
            method_label = self.method_label

        amount = self.amount

        currency = self.currency

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        in_flight = self.in_flight

        started_at: None | str | Unset
        if isinstance(self.started_at, Unset):
            started_at = UNSET
        elif isinstance(self.started_at, datetime.datetime):
            started_at = self.started_at.isoformat()
        else:
            started_at = self.started_at

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if invoice_id is not UNSET:
            field_dict["invoiceId"] = invoice_id
        if invoice_number is not UNSET:
            field_dict["invoiceNumber"] = invoice_number
        if method_type is not UNSET:
            field_dict["methodType"] = method_type
        if method_label is not UNSET:
            field_dict["methodLabel"] = method_label
        if amount is not UNSET:
            field_dict["amount"] = amount
        if currency is not UNSET:
            field_dict["currency"] = currency
        if status is not UNSET:
            field_dict["status"] = status
        if in_flight is not UNSET:
            field_dict["inFlight"] = in_flight
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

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


        _method_type = d.pop("methodType", UNSET)
        method_type: PaymentChargeMethodType | Unset
        if isinstance(_method_type,  Unset):
            method_type = UNSET
        else:
            method_type = check_payment_charge_method_type(_method_type)




        def _parse_method_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        method_label = _parse_method_label(d.pop("methodLabel", UNSET))


        amount = d.pop("amount", UNSET)

        currency = d.pop("currency", UNSET)

        _status = d.pop("status", UNSET)
        status: PaymentChargeStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_payment_charge_status(_status)




        in_flight = d.pop("inFlight", UNSET)

        def _parse_started_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_at_type_0 = datetime.datetime.fromisoformat(data)



                return started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        started_at = _parse_started_at(d.pop("startedAt", UNSET))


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


        payment_charge = cls(
            id=id,
            invoice_id=invoice_id,
            invoice_number=invoice_number,
            method_type=method_type,
            method_label=method_label,
            amount=amount,
            currency=currency,
            status=status,
            in_flight=in_flight,
            started_at=started_at,
            updated_at=updated_at,
        )


        payment_charge.additional_properties = d
        return payment_charge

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
