from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="GetDataPoiUtilisationResponse200ResultPointsItem")



@_attrs_define
class GetDataPoiUtilisationResponse200ResultPointsItem:
    """ 
        Attributes:
            time (datetime.datetime):
            nni_download_mbps (float | None | Unset): NNI traffic toward your end users.
            nni_upload_mbps (float | None | Unset): NNI traffic from your end users.
            bng_download_mbps (float | None | Unset): The POI's outer-tag traffic on the BNG, toward your end users.
            bng_upload_mbps (float | None | Unset): The POI's outer-tag traffic on the BNG, from your end users.
     """

    time: datetime.datetime
    nni_download_mbps: float | None | Unset = UNSET
    nni_upload_mbps: float | None | Unset = UNSET
    bng_download_mbps: float | None | Unset = UNSET
    bng_upload_mbps: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        time = self.time.isoformat()

        nni_download_mbps: float | None | Unset
        if isinstance(self.nni_download_mbps, Unset):
            nni_download_mbps = UNSET
        else:
            nni_download_mbps = self.nni_download_mbps

        nni_upload_mbps: float | None | Unset
        if isinstance(self.nni_upload_mbps, Unset):
            nni_upload_mbps = UNSET
        else:
            nni_upload_mbps = self.nni_upload_mbps

        bng_download_mbps: float | None | Unset
        if isinstance(self.bng_download_mbps, Unset):
            bng_download_mbps = UNSET
        else:
            bng_download_mbps = self.bng_download_mbps

        bng_upload_mbps: float | None | Unset
        if isinstance(self.bng_upload_mbps, Unset):
            bng_upload_mbps = UNSET
        else:
            bng_upload_mbps = self.bng_upload_mbps


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "time": time,
        })
        if nni_download_mbps is not UNSET:
            field_dict["nniDownloadMbps"] = nni_download_mbps
        if nni_upload_mbps is not UNSET:
            field_dict["nniUploadMbps"] = nni_upload_mbps
        if bng_download_mbps is not UNSET:
            field_dict["bngDownloadMbps"] = bng_download_mbps
        if bng_upload_mbps is not UNSET:
            field_dict["bngUploadMbps"] = bng_upload_mbps

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        time = datetime.datetime.fromisoformat(d.pop("time"))




        def _parse_nni_download_mbps(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        nni_download_mbps = _parse_nni_download_mbps(d.pop("nniDownloadMbps", UNSET))


        def _parse_nni_upload_mbps(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        nni_upload_mbps = _parse_nni_upload_mbps(d.pop("nniUploadMbps", UNSET))


        def _parse_bng_download_mbps(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        bng_download_mbps = _parse_bng_download_mbps(d.pop("bngDownloadMbps", UNSET))


        def _parse_bng_upload_mbps(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        bng_upload_mbps = _parse_bng_upload_mbps(d.pop("bngUploadMbps", UNSET))


        get_data_poi_utilisation_response_200_result_points_item = cls(
            time=time,
            nni_download_mbps=nni_download_mbps,
            nni_upload_mbps=nni_upload_mbps,
            bng_download_mbps=bng_download_mbps,
            bng_upload_mbps=bng_upload_mbps,
        )


        get_data_poi_utilisation_response_200_result_points_item.additional_properties = d
        return get_data_poi_utilisation_response_200_result_points_item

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
