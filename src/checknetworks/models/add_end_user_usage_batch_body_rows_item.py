from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_usage_input_gst import check_end_user_usage_input_gst
from ..models.end_user_usage_input_gst import EndUserUsageInputGst
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="AddEndUserUsageBatchBodyRowsItem")



@_attrs_define
class AddEndUserUsageBatchBodyRowsItem:
    """ 
        Attributes:
            usage_date (datetime.date): The day of the usage. It cannot be in the future. It cannot be in a bill period the
                end user already has a held or issued invoice for. Example: 2026-07-10.
            description (str): What the usage was. On a summary invoice, records with the same description, unit, unit price
                and GST treatment make one line. On a detailed invoice each record is its own line. Example: Managed service
                hours.
            quantity (float | str): How much, above 0, to up to four decimal places. Example: 1.5.
            unit (str):  Example: hours.
            unit_price (float | str): The price of one unit in dollars, **ex GST**. It starts from 0 and can have up to five
                decimal places. Example: 120.00.
            reference (str): Your own reference for the record. It is unique on your account. We refuse a record whose
                reference you already added, so you can resend safely. Example: JOB-20931.
            end_user (str): The end user's number. Example: 5012345678.
            gst (EndUserUsageInputGst | Unset): The GST treatment. `gst` when left out. Default: 'gst'.
            service (None | Unset | UUID): One of the end user's services the usage relates to, by its `assignmentId` from
                List an End User's Services.
     """

    usage_date: datetime.date
    description: str
    quantity: float | str
    unit: str
    unit_price: float | str
    reference: str
    end_user: str
    gst: EndUserUsageInputGst | Unset = 'gst'
    service: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        usage_date = self.usage_date.isoformat()

        description = self.description

        quantity: float | str
        quantity = self.quantity

        unit = self.unit

        unit_price: float | str
        unit_price = self.unit_price

        reference = self.reference

        end_user = self.end_user

        gst: str | Unset = UNSET
        if not isinstance(self.gst, Unset):
            gst = self.gst


        service: None | str | Unset
        if isinstance(self.service, Unset):
            service = UNSET
        elif isinstance(self.service, UUID):
            service = str(self.service)
        else:
            service = self.service


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "usageDate": usage_date,
            "description": description,
            "quantity": quantity,
            "unit": unit,
            "unitPrice": unit_price,
            "reference": reference,
            "endUser": end_user,
        })
        if gst is not UNSET:
            field_dict["gst"] = gst
        if service is not UNSET:
            field_dict["service"] = service

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        usage_date = datetime.date.fromisoformat(d.pop("usageDate"))




        description = d.pop("description")

        def _parse_quantity(data: object) -> float | str:
            return cast(float | str, data)

        quantity = _parse_quantity(d.pop("quantity"))


        unit = d.pop("unit")

        def _parse_unit_price(data: object) -> float | str:
            return cast(float | str, data)

        unit_price = _parse_unit_price(d.pop("unitPrice"))


        reference = d.pop("reference")

        end_user = d.pop("endUser")

        _gst = d.pop("gst", UNSET)
        gst: EndUserUsageInputGst | Unset
        if isinstance(_gst,  Unset):
            gst = UNSET
        else:
            gst = check_end_user_usage_input_gst(_gst)




        def _parse_service(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                service_type_0 = UUID(data)



                return service_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        service = _parse_service(d.pop("service", UNSET))


        add_end_user_usage_batch_body_rows_item = cls(
            usage_date=usage_date,
            description=description,
            quantity=quantity,
            unit=unit,
            unit_price=unit_price,
            reference=reference,
            end_user=end_user,
            gst=gst,
            service=service,
        )


        add_end_user_usage_batch_body_rows_item.additional_properties = d
        return add_end_user_usage_batch_body_rows_item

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
