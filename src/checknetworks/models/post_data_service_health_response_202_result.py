from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_data_service_health_response_202_result_status import check_post_data_service_health_response_202_result_status
from ..models.post_data_service_health_response_202_result_status import PostDataServiceHealthResponse202ResultStatus
from typing import cast
import datetime






T = TypeVar("T", bound="PostDataServiceHealthResponse202Result")



@_attrs_define
class PostDataServiceHealthResponse202Result:
    """ 
        Attributes:
            id (str): The report's id. Example: HRI000000004847.
            service_id (str): The service's product reference.
            status (PostDataServiceHealthResponse202ResultStatus):
            requested_at (datetime.datetime | None):
            message (str):
     """

    id: str
    service_id: str
    status: PostDataServiceHealthResponse202ResultStatus
    requested_at: datetime.datetime | None
    message: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        service_id = self.service_id

        status: str = self.status

        requested_at: None | str
        if isinstance(self.requested_at, datetime.datetime):
            requested_at = self.requested_at.isoformat()
        else:
            requested_at = self.requested_at

        message = self.message


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "serviceId": service_id,
            "status": status,
            "requestedAt": requested_at,
            "message": message,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        service_id = d.pop("serviceId")

        status = check_post_data_service_health_response_202_result_status(d.pop("status"))




        def _parse_requested_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                requested_at_type_0 = datetime.datetime.fromisoformat(data)



                return requested_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        requested_at = _parse_requested_at(d.pop("requestedAt"))


        message = d.pop("message")

        post_data_service_health_response_202_result = cls(
            id=id,
            service_id=service_id,
            status=status,
            requested_at=requested_at,
            message=message,
        )


        post_data_service_health_response_202_result.additional_properties = d
        return post_data_service_health_response_202_result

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
