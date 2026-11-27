from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_usage_record_gst import check_end_user_usage_record_gst
from ..models.end_user_usage_record_gst import EndUserUsageRecordGst
from ..models.end_user_usage_record_source import check_end_user_usage_record_source
from ..models.end_user_usage_record_source import EndUserUsageRecordSource
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="EndUserUsageRecord")



@_attrs_define
class EndUserUsageRecord:
    """ A record of usage you rated yourself, billed on your end user's next invoice. Money is a dollar string. The unit
    price can have up to five decimal places of a dollar. The amount is the quantity times the unit price, rounded up to
    the cent, as the invoice bills it. We work out GST under your own tax settings and the record's `gst` treatment.

        Attributes:
            id (UUID): The record's public id, for `DELETE /usage/{usageId}`. Example: 3e9a1c57-2b4d-4f80-a6c3-9d1e7b5f2a64.
            end_user (str): The end user's number. Example: 5012345678.
            usage_date (datetime.date): The day of the usage. Example: 2026-07-10.
            description (str): What the usage was, as it is printed on the invoice. Example: Managed service hours.
            quantity (str): How much, to up to four decimal places. Example: 1.5.
            unit (str): The unit of the quantity. Example: hours.
            unit_price_ex_gst (str): The price of one unit, ex GST. Example: 120.00.
            unit_price_gst (str): The GST on one unit. Example: 12.00.
            unit_price_inc_gst (str): The price of one unit with GST. Example: 132.00.
            amount_ex_gst (str): Quantity times unit price, ex GST, rounded up to the cent. Example: 180.00.
            amount_gst (str): The GST on the amount. Example: 18.00.
            amount_inc_gst (str): The amount with GST. Example: 198.00.
            currency (str):  Example: AUD.
            gst (EndUserUsageRecordGst): The GST treatment. `gst` adds GST. `free` and `exempt` add none.
            reference (str): Your own reference for the record, unique on your account. Example: JOB-20931.
            service (None | UUID): The end user's service the usage relates to, if you named one. It is the `assignmentId`
                from List an End User's Services.
            source (EndUserUsageRecordSource): How the record was added.
            billed (bool): Whether a held or issued invoice carries it. A billed record can no longer be removed.
            created_at (datetime.datetime | None | Unset):
     """

    id: UUID
    end_user: str
    usage_date: datetime.date
    description: str
    quantity: str
    unit: str
    unit_price_ex_gst: str
    unit_price_gst: str
    unit_price_inc_gst: str
    amount_ex_gst: str
    amount_gst: str
    amount_inc_gst: str
    currency: str
    gst: EndUserUsageRecordGst
    reference: str
    service: None | UUID
    source: EndUserUsageRecordSource
    billed: bool
    created_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        end_user = self.end_user

        usage_date = self.usage_date.isoformat()

        description = self.description

        quantity = self.quantity

        unit = self.unit

        unit_price_ex_gst = self.unit_price_ex_gst

        unit_price_gst = self.unit_price_gst

        unit_price_inc_gst = self.unit_price_inc_gst

        amount_ex_gst = self.amount_ex_gst

        amount_gst = self.amount_gst

        amount_inc_gst = self.amount_inc_gst

        currency = self.currency

        gst: str = self.gst

        reference = self.reference

        service: None | str
        if isinstance(self.service, UUID):
            service = str(self.service)
        else:
            service = self.service

        source: str = self.source

        billed = self.billed

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "endUser": end_user,
            "usageDate": usage_date,
            "description": description,
            "quantity": quantity,
            "unit": unit,
            "unitPriceExGst": unit_price_ex_gst,
            "unitPriceGst": unit_price_gst,
            "unitPriceIncGst": unit_price_inc_gst,
            "amountExGst": amount_ex_gst,
            "amountGst": amount_gst,
            "amountIncGst": amount_inc_gst,
            "currency": currency,
            "gst": gst,
            "reference": reference,
            "service": service,
            "source": source,
            "billed": billed,
        })
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        end_user = d.pop("endUser")

        usage_date = datetime.date.fromisoformat(d.pop("usageDate"))




        description = d.pop("description")

        quantity = d.pop("quantity")

        unit = d.pop("unit")

        unit_price_ex_gst = d.pop("unitPriceExGst")

        unit_price_gst = d.pop("unitPriceGst")

        unit_price_inc_gst = d.pop("unitPriceIncGst")

        amount_ex_gst = d.pop("amountExGst")

        amount_gst = d.pop("amountGst")

        amount_inc_gst = d.pop("amountIncGst")

        currency = d.pop("currency")

        gst = check_end_user_usage_record_gst(d.pop("gst"))




        reference = d.pop("reference")

        def _parse_service(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                service_type_0 = UUID(data)



                return service_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        service = _parse_service(d.pop("service"))


        source = check_end_user_usage_record_source(d.pop("source"))




        billed = d.pop("billed")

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


        end_user_usage_record = cls(
            id=id,
            end_user=end_user,
            usage_date=usage_date,
            description=description,
            quantity=quantity,
            unit=unit,
            unit_price_ex_gst=unit_price_ex_gst,
            unit_price_gst=unit_price_gst,
            unit_price_inc_gst=unit_price_inc_gst,
            amount_ex_gst=amount_ex_gst,
            amount_gst=amount_gst,
            amount_inc_gst=amount_inc_gst,
            currency=currency,
            gst=gst,
            reference=reference,
            service=service,
            source=source,
            billed=billed,
            created_at=created_at,
        )


        end_user_usage_record.additional_properties = d
        return end_user_usage_record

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
