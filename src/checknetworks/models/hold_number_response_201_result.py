from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.hold_number_response_201_result_type import check_hold_number_response_201_result_type
from ..models.hold_number_response_201_result_type import HoldNumberResponse201ResultType
from typing import cast
import datetime






T = TypeVar("T", bound="HoldNumberResponse201Result")



@_attrs_define
class HoldNumberResponse201Result:
    """ 
        Attributes:
            hold_id (str): The hold, to order the number by.
            number (str):  Example: 61755512345.
            type_ (HoldNumberResponse201ResultType):
            szu (None | str):
            held_until (datetime.datetime):
     """

    hold_id: str
    number: str
    type_: HoldNumberResponse201ResultType
    szu: None | str
    held_until: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        hold_id = self.hold_id

        number = self.number

        type_: str = self.type_

        szu: None | str
        szu = self.szu

        held_until = self.held_until.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "holdId": hold_id,
            "number": number,
            "type": type_,
            "szu": szu,
            "heldUntil": held_until,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hold_id = d.pop("holdId")

        number = d.pop("number")

        type_ = check_hold_number_response_201_result_type(d.pop("type"))




        def _parse_szu(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        szu = _parse_szu(d.pop("szu"))


        held_until = datetime.datetime.fromisoformat(d.pop("heldUntil"))




        hold_number_response_201_result = cls(
            hold_id=hold_id,
            number=number,
            type_=type_,
            szu=szu,
            held_until=held_until,
        )


        hold_number_response_201_result.additional_properties = d
        return hold_number_response_201_result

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
