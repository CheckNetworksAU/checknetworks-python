from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="DataServiceDetailContractType0")



@_attrs_define
class DataServiceDetailContractType0:
    """ The service's contract term, as the portal's Contract Term card shows it. It says when the term ends, and what
    disconnecting today would charge, with the plan's and every add-on's charge together. Null for a service with no
    term. For another cease date, use `GET /data/services/{ref}/disconnect-quote`.

        Attributes:
            term_ends_on (datetime.date | None):  Example: 2027-09-21.
            currency (str):  Example: AUD.
            early_termination_charge_ex_gst (str): Dollars, ex GST. `0.00` once the term has ended, or when the charge was
                waived. Example: 123.45.
            early_termination_charge_gst (str):  Example: 12.35.
            early_termination_charge_inc_gst (str):  Example: 135.80.
            early_termination_charge_waived (bool): True when we waived the early termination charge. The charge is `0.00`
                though the service is still in its term, and a disconnect charges nothing.
     """

    term_ends_on: datetime.date | None
    currency: str
    early_termination_charge_ex_gst: str
    early_termination_charge_gst: str
    early_termination_charge_inc_gst: str
    early_termination_charge_waived: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        term_ends_on: None | str
        if isinstance(self.term_ends_on, datetime.date):
            term_ends_on = self.term_ends_on.isoformat()
        else:
            term_ends_on = self.term_ends_on

        currency = self.currency

        early_termination_charge_ex_gst = self.early_termination_charge_ex_gst

        early_termination_charge_gst = self.early_termination_charge_gst

        early_termination_charge_inc_gst = self.early_termination_charge_inc_gst

        early_termination_charge_waived = self.early_termination_charge_waived


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "termEndsOn": term_ends_on,
            "currency": currency,
            "earlyTerminationChargeExGst": early_termination_charge_ex_gst,
            "earlyTerminationChargeGst": early_termination_charge_gst,
            "earlyTerminationChargeIncGst": early_termination_charge_inc_gst,
            "earlyTerminationChargeWaived": early_termination_charge_waived,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_term_ends_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                term_ends_on_type_0 = datetime.date.fromisoformat(data)



                return term_ends_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        term_ends_on = _parse_term_ends_on(d.pop("termEndsOn"))


        currency = d.pop("currency")

        early_termination_charge_ex_gst = d.pop("earlyTerminationChargeExGst")

        early_termination_charge_gst = d.pop("earlyTerminationChargeGst")

        early_termination_charge_inc_gst = d.pop("earlyTerminationChargeIncGst")

        early_termination_charge_waived = d.pop("earlyTerminationChargeWaived")

        data_service_detail_contract_type_0 = cls(
            term_ends_on=term_ends_on,
            currency=currency,
            early_termination_charge_ex_gst=early_termination_charge_ex_gst,
            early_termination_charge_gst=early_termination_charge_gst,
            early_termination_charge_inc_gst=early_termination_charge_inc_gst,
            early_termination_charge_waived=early_termination_charge_waived,
        )


        data_service_detail_contract_type_0.additional_properties = d
        return data_service_detail_contract_type_0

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
