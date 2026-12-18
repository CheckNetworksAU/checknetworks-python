from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="DataServiceTrafficSeriesItem")



@_attrs_define
class DataServiceTrafficSeriesItem:
    """ 
        Attributes:
            at (datetime.datetime):
            download_mbps (float | None): Average traffic to the end user over the step. Example: 42.7.
            upload_mbps (float | None): Average traffic from the end user over the step. Example: 3.1.
     """

    at: datetime.datetime
    download_mbps: float | None
    upload_mbps: float | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        at = self.at.isoformat()

        download_mbps: float | None
        download_mbps = self.download_mbps

        upload_mbps: float | None
        upload_mbps = self.upload_mbps


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "at": at,
            "downloadMbps": download_mbps,
            "uploadMbps": upload_mbps,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        at = datetime.datetime.fromisoformat(d.pop("at"))




        def _parse_download_mbps(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        download_mbps = _parse_download_mbps(d.pop("downloadMbps"))


        def _parse_upload_mbps(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        upload_mbps = _parse_upload_mbps(d.pop("uploadMbps"))


        data_service_traffic_series_item = cls(
            at=at,
            download_mbps=download_mbps,
            upload_mbps=upload_mbps,
        )


        data_service_traffic_series_item.additional_properties = d
        return data_service_traffic_series_item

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
