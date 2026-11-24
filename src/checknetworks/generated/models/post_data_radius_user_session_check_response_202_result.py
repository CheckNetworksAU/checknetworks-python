from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_data_radius_user_session_check_response_202_result_source import check_post_data_radius_user_session_check_response_202_result_source
from ..models.post_data_radius_user_session_check_response_202_result_source import PostDataRadiusUserSessionCheckResponse202ResultSource
from ..models.post_data_radius_user_session_check_response_202_result_status import check_post_data_radius_user_session_check_response_202_result_status
from ..models.post_data_radius_user_session_check_response_202_result_status import PostDataRadiusUserSessionCheckResponse202ResultStatus
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PostDataRadiusUserSessionCheckResponse202Result")



@_attrs_define
class PostDataRadiusUserSessionCheckResponse202Result:
    """ 
        Attributes:
            id (str):  Example: USR123456789011.
            source (PostDataRadiusUserSessionCheckResponse202ResultSource):
            status (PostDataRadiusUserSessionCheckResponse202ResultStatus):
            message (str):  Example: We are retrieving this session from Opticomm. Check again in a minute or two, or
                subscribe to the data.radius.sessionRetrieved webhook to be told when it arrives..
            test_id (str | Unset): On `POST /data/radius/{ref}/session-check` only: the Session History test's reference.
                Absent when the test was started elsewhere and is not yet known here. Example: OTR000000004692.
     """

    id: str
    source: PostDataRadiusUserSessionCheckResponse202ResultSource
    status: PostDataRadiusUserSessionCheckResponse202ResultStatus
    message: str
    test_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        source: str = self.source

        status: str = self.status

        message = self.message

        test_id = self.test_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "source": source,
            "status": status,
            "message": message,
        })
        if test_id is not UNSET:
            field_dict["testId"] = test_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        source = check_post_data_radius_user_session_check_response_202_result_source(d.pop("source"))




        status = check_post_data_radius_user_session_check_response_202_result_status(d.pop("status"))




        message = d.pop("message")

        test_id = d.pop("testId", UNSET)

        post_data_radius_user_session_check_response_202_result = cls(
            id=id,
            source=source,
            status=status,
            message=message,
            test_id=test_id,
        )


        post_data_radius_user_session_check_response_202_result.additional_properties = d
        return post_data_radius_user_session_check_response_202_result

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
