from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.one_off_charge_service_type_type_1 import check_one_off_charge_service_type_type_1
from ..models.one_off_charge_service_type_type_1 import OneOffChargeServiceTypeType1
from ..models.one_off_charge_service_type_type_2_type_1 import check_one_off_charge_service_type_type_2_type_1
from ..models.one_off_charge_service_type_type_2_type_1 import OneOffChargeServiceTypeType2Type1
from ..models.one_off_charge_service_type_type_3_type_1 import check_one_off_charge_service_type_type_3_type_1
from ..models.one_off_charge_service_type_type_3_type_1 import OneOffChargeServiceTypeType3Type1
from ..models.one_off_charge_status import check_one_off_charge_status
from ..models.one_off_charge_status import OneOffChargeStatus
from ..models.one_off_charge_type import check_one_off_charge_type
from ..models.one_off_charge_type import OneOffChargeType
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="OneOffCharge")



@_attrs_define
class OneOffCharge:
    """ A one-off charge on your account, from the moment it is raised: a setup fee, an early termination, a port fee, a
    charge on a ticket and so on. It waits for your next invoice. Once an issued invoice carries it, `status` is
    `invoiced` and the invoice fields are set. The invoice line has the same `chargeId`, so you can match the two.

        Attributes:
            id (UUID): The charge's id. It stays the same once the charge is invoiced, and the invoice line carries it as
                `chargeId`. Example: 6f1d2c3b-4a59-4e68-9d7c-8b0a1f2e3d4c.
            type_ (OneOffChargeType): What the charge is for. `setup` is a product's setup fee or a one-off setup charge.
                `early_termination` ends a service inside its term. `port` is a number port's fee. `appointment` and
                `missed_appointment` are a technician's visit, and a visit missed. `ticket` is work done on a support ticket.
                `dishonour` is a failed direct debit's fee. `correction` is a rating correction to calls already invoiced.
                `late_usage` is usage that arrived after its invoice. `hardware` is equipment you bought from us. `adjustment`
                is any other charge our staff added. `other` is anything else. New values may be added, so treat an unknown one
                as `other`. Example: early_termination.
            description (str): The charge as the invoice line will describe it. Example: Early termination charge.
            status (OneOffChargeStatus): `pending` until an issued invoice carries it. A draft invoice does not count, and a
                charge on a voided invoice is pending again. `invoiced` once an issued invoice carries it. `cancelled` when it
                was withdrawn before that, for example a waived early termination. It will not be invoiced.
            service_type (None | OneOffChargeServiceTypeType1 | OneOffChargeServiceTypeType2Type1 |
                OneOffChargeServiceTypeType3Type1): The kind of service the charge is for, as invoice lines name it. Null for a
                charge on the account itself, or for a service the API has no reference for. Example: data_service.
            service_id (None | str): The service, as its own endpoints name it: for `data_service`, its service id; for
                `trunk` or `residential_line`, the SIP username; for `colocation_service`, the colocation service's id; for
                `number`, the number; for `port`, the port's reference. Example: AVC000123456789.
            external_ref (None | str): The reference you set on the service, if any. Example: CRM-SVC-1042.
            end_user (None | str): The number of the end user the service belongs to, if any. Example: 100042.
            amount_ex_gst (str): The charge without GST, as a dollar string. Example: 300.00.
            amount_gst (str): The GST. Before the charge is invoiced, this is worked out on the charge alone. Once it is
                invoiced, it is the invoice line's GST, which can differ by a cent. Example: 30.00.
            amount_inc_gst (str): The charge with GST. `amountExGst` plus `amountGst`. Example: 330.00.
            currency (str):  Example: AUD.
            raised_at (datetime.datetime): When the charge was raised.
            invoice_id (None | str): The `id` of the issued invoice that carries the charge, matching `GET
                /account/invoices`.
            invoice_number (None | str):  Example: INV-000123.
            invoiced_at (datetime.datetime | None): When that invoice was issued.
     """

    id: UUID
    type_: OneOffChargeType
    description: str
    status: OneOffChargeStatus
    service_type: None | OneOffChargeServiceTypeType1 | OneOffChargeServiceTypeType2Type1 | OneOffChargeServiceTypeType3Type1
    service_id: None | str
    external_ref: None | str
    end_user: None | str
    amount_ex_gst: str
    amount_gst: str
    amount_inc_gst: str
    currency: str
    raised_at: datetime.datetime
    invoice_id: None | str
    invoice_number: None | str
    invoiced_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        type_: str = self.type_

        description = self.description

        status: str = self.status

        service_type: None | str
        if isinstance(self.service_type, str):
            service_type = self.service_type
        elif isinstance(self.service_type, str):
            service_type = self.service_type
        elif isinstance(self.service_type, str):
            service_type = self.service_type
        else:
            service_type = self.service_type

        service_id: None | str
        service_id = self.service_id

        external_ref: None | str
        external_ref = self.external_ref

        end_user: None | str
        end_user = self.end_user

        amount_ex_gst = self.amount_ex_gst

        amount_gst = self.amount_gst

        amount_inc_gst = self.amount_inc_gst

        currency = self.currency

        raised_at = self.raised_at.isoformat()

        invoice_id: None | str
        invoice_id = self.invoice_id

        invoice_number: None | str
        invoice_number = self.invoice_number

        invoiced_at: None | str
        if isinstance(self.invoiced_at, datetime.datetime):
            invoiced_at = self.invoiced_at.isoformat()
        else:
            invoiced_at = self.invoiced_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "type": type_,
            "description": description,
            "status": status,
            "serviceType": service_type,
            "serviceId": service_id,
            "externalRef": external_ref,
            "endUser": end_user,
            "amountExGst": amount_ex_gst,
            "amountGst": amount_gst,
            "amountIncGst": amount_inc_gst,
            "currency": currency,
            "raisedAt": raised_at,
            "invoiceId": invoice_id,
            "invoiceNumber": invoice_number,
            "invoicedAt": invoiced_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        type_ = check_one_off_charge_type(d.pop("type"))




        description = d.pop("description")

        status = check_one_off_charge_status(d.pop("status"))




        def _parse_service_type(data: object) -> None | OneOffChargeServiceTypeType1 | OneOffChargeServiceTypeType2Type1 | OneOffChargeServiceTypeType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                service_type_type_1 = check_one_off_charge_service_type_type_1(data)



                return service_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                service_type_type_2_type_1 = check_one_off_charge_service_type_type_2_type_1(data)



                return service_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                service_type_type_3_type_1 = check_one_off_charge_service_type_type_3_type_1(data)



                return service_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OneOffChargeServiceTypeType1 | OneOffChargeServiceTypeType2Type1 | OneOffChargeServiceTypeType3Type1, data)

        service_type = _parse_service_type(d.pop("serviceType"))


        def _parse_service_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_id = _parse_service_id(d.pop("serviceId"))


        def _parse_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_ref = _parse_external_ref(d.pop("externalRef"))


        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        amount_ex_gst = d.pop("amountExGst")

        amount_gst = d.pop("amountGst")

        amount_inc_gst = d.pop("amountIncGst")

        currency = d.pop("currency")

        raised_at = datetime.datetime.fromisoformat(d.pop("raisedAt"))




        def _parse_invoice_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        invoice_id = _parse_invoice_id(d.pop("invoiceId"))


        def _parse_invoice_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        invoice_number = _parse_invoice_number(d.pop("invoiceNumber"))


        def _parse_invoiced_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                invoiced_at_type_0 = datetime.datetime.fromisoformat(data)



                return invoiced_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        invoiced_at = _parse_invoiced_at(d.pop("invoicedAt"))


        one_off_charge = cls(
            id=id,
            type_=type_,
            description=description,
            status=status,
            service_type=service_type,
            service_id=service_id,
            external_ref=external_ref,
            end_user=end_user,
            amount_ex_gst=amount_ex_gst,
            amount_gst=amount_gst,
            amount_inc_gst=amount_inc_gst,
            currency=currency,
            raised_at=raised_at,
            invoice_id=invoice_id,
            invoice_number=invoice_number,
            invoiced_at=invoiced_at,
        )


        one_off_charge.additional_properties = d
        return one_off_charge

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
