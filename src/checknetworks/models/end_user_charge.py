from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_charge_kind import check_end_user_charge_kind
from ..models.end_user_charge_kind import EndUserChargeKind
from ..models.end_user_charge_status import check_end_user_charge_status
from ..models.end_user_charge_status import EndUserChargeStatus
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="EndUserCharge")



@_attrs_define
class EndUserCharge:
    """ One of your own charges on an end user's bill. The amount is ex-GST. We
    add GST on the invoice.

        Attributes:
            id (UUID): The charge's public id, for `/end-users/{endUser}/charges/{chargeId}`. Example:
                5b8e2c71-9d4a-4f36-8e0b-1a7c3d9f6e25.
            kind (EndUserChargeKind): A recurring charge bills each month in advance. A once-off charge bills once, on the
                next invoice.
            description (str):  Example: Managed Wi-Fi support.
            price_ex_gst (str): The amount, ex-GST. It is charged each month for a recurring charge, and once for a once-off
                charge. Example: 25.00.
            price_gst (str):  Example: 2.50.
            price_inc_gst (str):  Example: 27.50.
            currency (str):  Example: AUD.
            starts_on (datetime.date): The start date for a recurring charge, or the date of the charge for a once-off
                charge.
            ends_on (datetime.date | None): The last day a recurring charge bills. Null for no end, and for a once-off
                charge.
            bill_from (datetime.date | None): The first day a recurring charge bills from. Null for a once-off charge.
            invoiced (bool): True once a held or issued invoice carries the charge. A once-off
                charge can then no longer change or be removed. A recurring charge can
                change only its description, its amount for periods not yet charged, and
                its end date. You end it rather than remove it.
            status (EndUserChargeStatus):
     """

    id: UUID
    kind: EndUserChargeKind
    description: str
    price_ex_gst: str
    price_gst: str
    price_inc_gst: str
    currency: str
    starts_on: datetime.date
    ends_on: datetime.date | None
    bill_from: datetime.date | None
    invoiced: bool
    status: EndUserChargeStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind: str = self.kind

        description = self.description

        price_ex_gst = self.price_ex_gst

        price_gst = self.price_gst

        price_inc_gst = self.price_inc_gst

        currency = self.currency

        starts_on = self.starts_on.isoformat()

        ends_on: None | str
        if isinstance(self.ends_on, datetime.date):
            ends_on = self.ends_on.isoformat()
        else:
            ends_on = self.ends_on

        bill_from: None | str
        if isinstance(self.bill_from, datetime.date):
            bill_from = self.bill_from.isoformat()
        else:
            bill_from = self.bill_from

        invoiced = self.invoiced

        status: str = self.status


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "kind": kind,
            "description": description,
            "priceExGst": price_ex_gst,
            "priceGst": price_gst,
            "priceIncGst": price_inc_gst,
            "currency": currency,
            "startsOn": starts_on,
            "endsOn": ends_on,
            "billFrom": bill_from,
            "invoiced": invoiced,
            "status": status,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        kind = check_end_user_charge_kind(d.pop("kind"))




        description = d.pop("description")

        price_ex_gst = d.pop("priceExGst")

        price_gst = d.pop("priceGst")

        price_inc_gst = d.pop("priceIncGst")

        currency = d.pop("currency")

        starts_on = datetime.date.fromisoformat(d.pop("startsOn"))




        def _parse_ends_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ends_on_type_0 = datetime.date.fromisoformat(data)



                return ends_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        ends_on = _parse_ends_on(d.pop("endsOn"))


        def _parse_bill_from(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                bill_from_type_0 = datetime.date.fromisoformat(data)



                return bill_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        bill_from = _parse_bill_from(d.pop("billFrom"))


        invoiced = d.pop("invoiced")

        status = check_end_user_charge_status(d.pop("status"))




        end_user_charge = cls(
            id=id,
            kind=kind,
            description=description,
            price_ex_gst=price_ex_gst,
            price_gst=price_gst,
            price_inc_gst=price_inc_gst,
            currency=currency,
            starts_on=starts_on,
            ends_on=ends_on,
            bill_from=bill_from,
            invoiced=invoiced,
            status=status,
        )


        end_user_charge.additional_properties = d
        return end_user_charge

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
