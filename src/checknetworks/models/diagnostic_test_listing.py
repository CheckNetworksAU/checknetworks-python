from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="DiagnosticTestListing")



@_attrs_define
class DiagnosticTestListing:
    """ 
        Attributes:
            id (str | Unset): The ID of the Diagnostic Test
            type_ (str | Unset): The Type of Test that was run
            status (str | Unset): The Status of Diagnostic Test
            result (str | Unset): The Result of the Diagnostic Test
            request_date_time (str | Unset): When the Diagnostic Test was requested.
     """

    id: str | Unset = UNSET
    type_: str | Unset = UNSET
    status: str | Unset = UNSET
    result: str | Unset = UNSET
    request_date_time: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_ = self.type_

        status = self.status

        result = self.result

        request_date_time = self.request_date_time


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if type_ is not UNSET:
            field_dict["type"] = type_
        if status is not UNSET:
            field_dict["status"] = status
        if result is not UNSET:
            field_dict["result"] = result
        if request_date_time is not UNSET:
            field_dict["requestDateTime"] = request_date_time

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        type_ = d.pop("type", UNSET)

        status = d.pop("status", UNSET)

        result = d.pop("result", UNSET)

        request_date_time = d.pop("requestDateTime", UNSET)

        diagnostic_test_listing = cls(
            id=id,
            type_=type_,
            status=status,
            result=result,
            request_date_time=request_date_time,
        )


        diagnostic_test_listing.additional_properties = d
        return diagnostic_test_listing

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
