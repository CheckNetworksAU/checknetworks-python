from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ListAccountCallRatesResponse200ResultsItem")



@_attrs_define
class ListAccountCallRatesResponse200ResultsItem:
    """ 
        Attributes:
            destination (str | Unset):  Example: Australia Mobile.
            prefixes (list[str] | Unset):
            per_minute_ex_gst (str | Unset): To 4 decimal places. Example: 0.0800.
            per_minute_gst (str | Unset):
            per_minute_inc_gst (str | Unset):
            connection_fee_ex_gst (str | Unset):
            connection_fee_gst (str | Unset):
            connection_fee_inc_gst (str | Unset):
            minimum_charge_ex_gst (str | Unset):
            minimum_charge_gst (str | Unset):
            minimum_charge_inc_gst (str | Unset):
            currency (str | Unset):
            first_increment_seconds (int | Unset):
            subsequent_increment_seconds (int | Unset):
            billing (str | Unset): The increments as the portal writes them. Example: 60/60.
     """

    destination: str | Unset = UNSET
    prefixes: list[str] | Unset = UNSET
    per_minute_ex_gst: str | Unset = UNSET
    per_minute_gst: str | Unset = UNSET
    per_minute_inc_gst: str | Unset = UNSET
    connection_fee_ex_gst: str | Unset = UNSET
    connection_fee_gst: str | Unset = UNSET
    connection_fee_inc_gst: str | Unset = UNSET
    minimum_charge_ex_gst: str | Unset = UNSET
    minimum_charge_gst: str | Unset = UNSET
    minimum_charge_inc_gst: str | Unset = UNSET
    currency: str | Unset = UNSET
    first_increment_seconds: int | Unset = UNSET
    subsequent_increment_seconds: int | Unset = UNSET
    billing: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        destination = self.destination

        prefixes: list[str] | Unset = UNSET
        if not isinstance(self.prefixes, Unset):
            prefixes = self.prefixes



        per_minute_ex_gst = self.per_minute_ex_gst

        per_minute_gst = self.per_minute_gst

        per_minute_inc_gst = self.per_minute_inc_gst

        connection_fee_ex_gst = self.connection_fee_ex_gst

        connection_fee_gst = self.connection_fee_gst

        connection_fee_inc_gst = self.connection_fee_inc_gst

        minimum_charge_ex_gst = self.minimum_charge_ex_gst

        minimum_charge_gst = self.minimum_charge_gst

        minimum_charge_inc_gst = self.minimum_charge_inc_gst

        currency = self.currency

        first_increment_seconds = self.first_increment_seconds

        subsequent_increment_seconds = self.subsequent_increment_seconds

        billing = self.billing


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if destination is not UNSET:
            field_dict["destination"] = destination
        if prefixes is not UNSET:
            field_dict["prefixes"] = prefixes
        if per_minute_ex_gst is not UNSET:
            field_dict["perMinuteExGst"] = per_minute_ex_gst
        if per_minute_gst is not UNSET:
            field_dict["perMinuteGst"] = per_minute_gst
        if per_minute_inc_gst is not UNSET:
            field_dict["perMinuteIncGst"] = per_minute_inc_gst
        if connection_fee_ex_gst is not UNSET:
            field_dict["connectionFeeExGst"] = connection_fee_ex_gst
        if connection_fee_gst is not UNSET:
            field_dict["connectionFeeGst"] = connection_fee_gst
        if connection_fee_inc_gst is not UNSET:
            field_dict["connectionFeeIncGst"] = connection_fee_inc_gst
        if minimum_charge_ex_gst is not UNSET:
            field_dict["minimumChargeExGst"] = minimum_charge_ex_gst
        if minimum_charge_gst is not UNSET:
            field_dict["minimumChargeGst"] = minimum_charge_gst
        if minimum_charge_inc_gst is not UNSET:
            field_dict["minimumChargeIncGst"] = minimum_charge_inc_gst
        if currency is not UNSET:
            field_dict["currency"] = currency
        if first_increment_seconds is not UNSET:
            field_dict["firstIncrementSeconds"] = first_increment_seconds
        if subsequent_increment_seconds is not UNSET:
            field_dict["subsequentIncrementSeconds"] = subsequent_increment_seconds
        if billing is not UNSET:
            field_dict["billing"] = billing

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        destination = d.pop("destination", UNSET)

        prefixes = cast(list[str], d.pop("prefixes", UNSET))


        per_minute_ex_gst = d.pop("perMinuteExGst", UNSET)

        per_minute_gst = d.pop("perMinuteGst", UNSET)

        per_minute_inc_gst = d.pop("perMinuteIncGst", UNSET)

        connection_fee_ex_gst = d.pop("connectionFeeExGst", UNSET)

        connection_fee_gst = d.pop("connectionFeeGst", UNSET)

        connection_fee_inc_gst = d.pop("connectionFeeIncGst", UNSET)

        minimum_charge_ex_gst = d.pop("minimumChargeExGst", UNSET)

        minimum_charge_gst = d.pop("minimumChargeGst", UNSET)

        minimum_charge_inc_gst = d.pop("minimumChargeIncGst", UNSET)

        currency = d.pop("currency", UNSET)

        first_increment_seconds = d.pop("firstIncrementSeconds", UNSET)

        subsequent_increment_seconds = d.pop("subsequentIncrementSeconds", UNSET)

        billing = d.pop("billing", UNSET)

        list_account_call_rates_response_200_results_item = cls(
            destination=destination,
            prefixes=prefixes,
            per_minute_ex_gst=per_minute_ex_gst,
            per_minute_gst=per_minute_gst,
            per_minute_inc_gst=per_minute_inc_gst,
            connection_fee_ex_gst=connection_fee_ex_gst,
            connection_fee_gst=connection_fee_gst,
            connection_fee_inc_gst=connection_fee_inc_gst,
            minimum_charge_ex_gst=minimum_charge_ex_gst,
            minimum_charge_gst=minimum_charge_gst,
            minimum_charge_inc_gst=minimum_charge_inc_gst,
            currency=currency,
            first_increment_seconds=first_increment_seconds,
            subsequent_increment_seconds=subsequent_increment_seconds,
            billing=billing,
        )


        list_account_call_rates_response_200_results_item.additional_properties = d
        return list_account_call_rates_response_200_results_item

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
