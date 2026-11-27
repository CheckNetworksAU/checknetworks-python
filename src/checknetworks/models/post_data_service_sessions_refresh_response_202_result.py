from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_data_service_sessions_refresh_response_202_result_status import check_post_data_service_sessions_refresh_response_202_result_status
from ..models.post_data_service_sessions_refresh_response_202_result_status import PostDataServiceSessionsRefreshResponse202ResultStatus
from typing import cast






T = TypeVar("T", bound="PostDataServiceSessionsRefreshResponse202Result")



@_attrs_define
class PostDataServiceSessionsRefreshResponse202Result:
    """ 
        Attributes:
            id (str): The service's product reference.
            test_id (str): The Session History test's reference. Example: OTR000000004851.
            status (PostDataServiceSessionsRefreshResponse202ResultStatus):
            message (str):
     """

    id: str
    test_id: str
    status: PostDataServiceSessionsRefreshResponse202ResultStatus
    message: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        test_id = self.test_id

        status: str = self.status

        message = self.message


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "testId": test_id,
            "status": status,
            "message": message,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        test_id = d.pop("testId")

        status = check_post_data_service_sessions_refresh_response_202_result_status(d.pop("status"))




        message = d.pop("message")

        post_data_service_sessions_refresh_response_202_result = cls(
            id=id,
            test_id=test_id,
            status=status,
            message=message,
        )


        post_data_service_sessions_refresh_response_202_result.additional_properties = d
        return post_data_service_sessions_refresh_response_202_result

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
