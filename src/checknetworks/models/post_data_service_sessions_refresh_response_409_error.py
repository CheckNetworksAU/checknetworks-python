from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="PostDataServiceSessionsRefreshResponse409Error")



@_attrs_define
class PostDataServiceSessionsRefreshResponse409Error:
    """ 
        Attributes:
            status (int):
            code (str):
            reason (str):
            test_id (str | Unset): The running test's reference. Absent when it was started elsewhere and is not yet known
                here.
     """

    status: int
    code: str
    reason: str
    test_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status = self.status

        code = self.code

        reason = self.reason

        test_id = self.test_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
            "code": code,
            "reason": reason,
        })
        if test_id is not UNSET:
            field_dict["testId"] = test_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = d.pop("status")

        code = d.pop("code")

        reason = d.pop("reason")

        test_id = d.pop("testId", UNSET)

        post_data_service_sessions_refresh_response_409_error = cls(
            status=status,
            code=code,
            reason=reason,
            test_id=test_id,
        )


        post_data_service_sessions_refresh_response_409_error.additional_properties = d
        return post_data_service_sessions_refresh_response_409_error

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
