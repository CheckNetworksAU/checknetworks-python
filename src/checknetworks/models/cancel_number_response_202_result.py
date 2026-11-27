from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.cancel_number_response_202_result_status import CancelNumberResponse202ResultStatus
from ..models.cancel_number_response_202_result_status import check_cancel_number_response_202_result_status
from typing import cast






T = TypeVar("T", bound="CancelNumberResponse202Result")



@_attrs_define
class CancelNumberResponse202Result:
    """ 
        Attributes:
            number (str):  Example: 61299999999.
            status (CancelNumberResponse202ResultStatus):
     """

    number: str
    status: CancelNumberResponse202ResultStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        number = self.number

        status: str = self.status


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "number": number,
            "status": status,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        number = d.pop("number")

        status = check_cancel_number_response_202_result_status(d.pop("status"))




        cancel_number_response_202_result = cls(
            number=number,
            status=status,
        )


        cancel_number_response_202_result.additional_properties = d
        return cancel_number_response_202_result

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
