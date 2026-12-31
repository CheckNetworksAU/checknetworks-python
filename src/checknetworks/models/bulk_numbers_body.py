from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.bulk_numbers_body_action import BulkNumbersBodyAction
from ..models.bulk_numbers_body_action import check_bulk_numbers_body_action
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="BulkNumbersBody")



@_attrs_define
class BulkNumbersBody:
    """ 
        Attributes:
            action (BulkNumbersBodyAction):
            numbers (list[str]): The numbers, E.164 (`61299999999`, with or without `+`).
            trunk (str | Unset): The trunk's `sipUsername`. Required for `route`, and only for `route`.
            emergency_address_id (UUID | Unset): One of your emergency addresses. Required for `emergencyAddress`, and only
                for `emergencyAddress`.
            unwelcome_calls (bool | Unset): Only for `release`. Send `true` when every number in the call is released
                because of unwelcome or threatening calls. Each then cools off for 12 months, whatever its type. Default: False.
            out_of_area_acknowledged (bool | Unset): Only for `emergencyAddress`. `true` confirms that each customer has
                been given the out of area notice in writing and understands it. Needed when the call gives an Australian
                geographic number its first address, or another one, and the address is outside the number's area, or we could
                not place it. We do not ask again for a number whose customer acknowledged the notice at the same address.
                Without it the whole call is a 422 on this field, with the notice in the message, and no number changes.
                Default: False.
     """

    action: BulkNumbersBodyAction
    numbers: list[str]
    trunk: str | Unset = UNSET
    emergency_address_id: UUID | Unset = UNSET
    unwelcome_calls: bool | Unset = False
    out_of_area_acknowledged: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        action: str = self.action

        numbers = self.numbers



        trunk = self.trunk

        emergency_address_id: str | Unset = UNSET
        if not isinstance(self.emergency_address_id, Unset):
            emergency_address_id = str(self.emergency_address_id)

        unwelcome_calls = self.unwelcome_calls

        out_of_area_acknowledged = self.out_of_area_acknowledged


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "action": action,
            "numbers": numbers,
        })
        if trunk is not UNSET:
            field_dict["trunk"] = trunk
        if emergency_address_id is not UNSET:
            field_dict["emergencyAddressId"] = emergency_address_id
        if unwelcome_calls is not UNSET:
            field_dict["unwelcomeCalls"] = unwelcome_calls
        if out_of_area_acknowledged is not UNSET:
            field_dict["outOfAreaAcknowledged"] = out_of_area_acknowledged

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        action = check_bulk_numbers_body_action(d.pop("action"))




        numbers = cast(list[str], d.pop("numbers"))


        trunk = d.pop("trunk", UNSET)

        _emergency_address_id = d.pop("emergencyAddressId", UNSET)
        emergency_address_id: UUID | Unset
        if isinstance(_emergency_address_id,  Unset):
            emergency_address_id = UNSET
        else:
            emergency_address_id = UUID(_emergency_address_id)




        unwelcome_calls = d.pop("unwelcomeCalls", UNSET)

        out_of_area_acknowledged = d.pop("outOfAreaAcknowledged", UNSET)

        bulk_numbers_body = cls(
            action=action,
            numbers=numbers,
            trunk=trunk,
            emergency_address_id=emergency_address_id,
            unwelcome_calls=unwelcome_calls,
            out_of_area_acknowledged=out_of_area_acknowledged,
        )


        bulk_numbers_body.additional_properties = d
        return bulk_numbers_body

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
