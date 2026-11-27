from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateRetailPlanDestinationBody")



@_attrs_define
class UpdateRetailPlanDestinationBody:
    """ 
        Attributes:
            name (str | Unset):
            per_minute (float | str | Unset): The rate per minute, ex-GST. Example: 0.035.
            connection_fee (float | str | Unset): The charge for each answered call, ex-GST.
            minimum_charge (float | str | Unset): The least an answered call costs, ex-GST.
            first_increment_seconds (int | Unset):
            subsequent_increment_seconds (int | Unset):
     """

    name: str | Unset = UNSET
    per_minute: float | str | Unset = UNSET
    connection_fee: float | str | Unset = UNSET
    minimum_charge: float | str | Unset = UNSET
    first_increment_seconds: int | Unset = UNSET
    subsequent_increment_seconds: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        per_minute: float | str | Unset
        if isinstance(self.per_minute, Unset):
            per_minute = UNSET
        else:
            per_minute = self.per_minute

        connection_fee: float | str | Unset
        if isinstance(self.connection_fee, Unset):
            connection_fee = UNSET
        else:
            connection_fee = self.connection_fee

        minimum_charge: float | str | Unset
        if isinstance(self.minimum_charge, Unset):
            minimum_charge = UNSET
        else:
            minimum_charge = self.minimum_charge

        first_increment_seconds = self.first_increment_seconds

        subsequent_increment_seconds = self.subsequent_increment_seconds


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if per_minute is not UNSET:
            field_dict["perMinute"] = per_minute
        if connection_fee is not UNSET:
            field_dict["connectionFee"] = connection_fee
        if minimum_charge is not UNSET:
            field_dict["minimumCharge"] = minimum_charge
        if first_increment_seconds is not UNSET:
            field_dict["firstIncrementSeconds"] = first_increment_seconds
        if subsequent_increment_seconds is not UNSET:
            field_dict["subsequentIncrementSeconds"] = subsequent_increment_seconds

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        def _parse_per_minute(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        per_minute = _parse_per_minute(d.pop("perMinute", UNSET))


        def _parse_connection_fee(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        connection_fee = _parse_connection_fee(d.pop("connectionFee", UNSET))


        def _parse_minimum_charge(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        minimum_charge = _parse_minimum_charge(d.pop("minimumCharge", UNSET))


        first_increment_seconds = d.pop("firstIncrementSeconds", UNSET)

        subsequent_increment_seconds = d.pop("subsequentIncrementSeconds", UNSET)

        update_retail_plan_destination_body = cls(
            name=name,
            per_minute=per_minute,
            connection_fee=connection_fee,
            minimum_charge=minimum_charge,
            first_increment_seconds=first_increment_seconds,
            subsequent_increment_seconds=subsequent_increment_seconds,
        )


        update_retail_plan_destination_body.additional_properties = d
        return update_retail_plan_destination_body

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
