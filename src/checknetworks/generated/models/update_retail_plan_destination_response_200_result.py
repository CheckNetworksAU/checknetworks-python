from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateRetailPlanDestinationResponse200Result")



@_attrs_define
class UpdateRetailPlanDestinationResponse200Result:
    """ 
        Attributes:
            name (str | Unset):  Example: Australia Mobile.
            prefix (str | Unset): The number prefix, in E.164 digits without the `+`. It names the destination on every
                version. Example: 614.
            per_minute_ex_gst (str | Unset): The rate per minute, ex-GST. Example: 0.03.
            per_minute_gst (str | Unset):  Example: 0.003.
            per_minute_inc_gst (str | Unset):  Example: 0.033.
            connection_fee_ex_gst (str | Unset): The charge for each answered call, ex-GST. Example: 0.075.
            connection_fee_gst (str | Unset):  Example: 0.0075.
            connection_fee_inc_gst (str | Unset):  Example: 0.0825.
            minimum_charge_ex_gst (str | Unset): The least an answered call costs, ex-GST. Example: 0.00.
            minimum_charge_gst (str | Unset):  Example: 0.00.
            minimum_charge_inc_gst (str | Unset):  Example: 0.00.
            currency (str | Unset):  Example: AUD.
            first_increment_seconds (int | Unset): The first billing increment, in seconds. Example: 60.
            subsequent_increment_seconds (int | Unset): Each billing increment after the first, in seconds. Example: 60.
            version (int | None | Unset): The draft's version number.
     """

    name: str | Unset = UNSET
    prefix: str | Unset = UNSET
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
    version: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        prefix = self.prefix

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

        version: int | None | Unset
        if isinstance(self.version, Unset):
            version = UNSET
        else:
            version = self.version


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if prefix is not UNSET:
            field_dict["prefix"] = prefix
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
        if version is not UNSET:
            field_dict["version"] = version

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        prefix = d.pop("prefix", UNSET)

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

        def _parse_version(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        version = _parse_version(d.pop("version", UNSET))


        update_retail_plan_destination_response_200_result = cls(
            name=name,
            prefix=prefix,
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
            version=version,
        )


        update_retail_plan_destination_response_200_result.additional_properties = d
        return update_retail_plan_destination_response_200_result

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
