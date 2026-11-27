from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="PostRequestReportResponse201Result")



@_attrs_define
class PostRequestReportResponse201Result:
    """ 
        Attributes:
            hr_id (str | Unset): The Service Health record identifier (HRI Example: HRI0000000000001.
            request_status (str | Unset): Carrier acceptance status of the request. Example: Pending.
            overall (None | str | Unset): The overall condition. It is null until the report completes.
            requested_at (datetime.datetime | Unset): When the report was requested.
     """

    hr_id: str | Unset = UNSET
    request_status: str | Unset = UNSET
    overall: None | str | Unset = UNSET
    requested_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        hr_id = self.hr_id

        request_status = self.request_status

        overall: None | str | Unset
        if isinstance(self.overall, Unset):
            overall = UNSET
        else:
            overall = self.overall

        requested_at: str | Unset = UNSET
        if not isinstance(self.requested_at, Unset):
            requested_at = self.requested_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if hr_id is not UNSET:
            field_dict["hrId"] = hr_id
        if request_status is not UNSET:
            field_dict["requestStatus"] = request_status
        if overall is not UNSET:
            field_dict["overall"] = overall
        if requested_at is not UNSET:
            field_dict["requestedAt"] = requested_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hr_id = d.pop("hrId", UNSET)

        request_status = d.pop("requestStatus", UNSET)

        def _parse_overall(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        overall = _parse_overall(d.pop("overall", UNSET))


        _requested_at = d.pop("requestedAt", UNSET)
        requested_at: datetime.datetime | Unset
        if isinstance(_requested_at,  Unset):
            requested_at = UNSET
        else:
            requested_at = datetime.datetime.fromisoformat(_requested_at)




        post_request_report_response_201_result = cls(
            hr_id=hr_id,
            request_status=request_status,
            overall=overall,
            requested_at=requested_at,
        )


        post_request_report_response_201_result.additional_properties = d
        return post_request_report_response_201_result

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
