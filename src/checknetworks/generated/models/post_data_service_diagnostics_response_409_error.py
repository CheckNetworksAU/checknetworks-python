from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="PostDataServiceDiagnosticsResponse409Error")



@_attrs_define
class PostDataServiceDiagnosticsResponse409Error:
    """ 
        Attributes:
            status (int):
            code (str):
            reason (str):
            running_test_id (str): The id of the test still running.
     """

    status: int
    code: str
    reason: str
    running_test_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status = self.status

        code = self.code

        reason = self.reason

        running_test_id = self.running_test_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
            "code": code,
            "reason": reason,
            "runningTestId": running_test_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = d.pop("status")

        code = d.pop("code")

        reason = d.pop("reason")

        running_test_id = d.pop("runningTestId")

        post_data_service_diagnostics_response_409_error = cls(
            status=status,
            code=code,
            reason=reason,
            running_test_id=running_test_id,
        )


        post_data_service_diagnostics_response_409_error.additional_properties = d
        return post_data_service_diagnostics_response_409_error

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
