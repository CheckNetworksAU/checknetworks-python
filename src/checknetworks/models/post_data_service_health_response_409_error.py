from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="PostDataServiceHealthResponse409Error")



@_attrs_define
class PostDataServiceHealthResponse409Error:
    """ 
        Attributes:
            status (int):
            code (str):
            reason (str):
            report_id (str | Unset): The id of the report on its way. Absent when it was asked for elsewhere and is not yet
                known here.
     """

    status: int
    code: str
    reason: str
    report_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status = self.status

        code = self.code

        reason = self.reason

        report_id = self.report_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
            "code": code,
            "reason": reason,
        })
        if report_id is not UNSET:
            field_dict["reportId"] = report_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = d.pop("status")

        code = d.pop("code")

        reason = d.pop("reason")

        report_id = d.pop("reportId", UNSET)

        post_data_service_health_response_409_error = cls(
            status=status,
            code=code,
            reason=reason,
            report_id=report_id,
        )


        post_data_service_health_response_409_error.additional_properties = d
        return post_data_service_health_response_409_error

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
