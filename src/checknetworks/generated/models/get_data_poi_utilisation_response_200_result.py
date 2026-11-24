from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.get_data_poi_utilisation_response_200_result_points_item import GetDataPoiUtilisationResponse200ResultPointsItem





T = TypeVar("T", bound="GetDataPoiUtilisationResponse200Result")



@_attrs_define
class GetDataPoiUtilisationResponse200Result:
    """ 
        Attributes:
            poi (str): The POI's code.
            from_ (datetime.datetime):
            to (datetime.datetime):
            step_seconds (int): The time between points. Example: 300.
            capacity_mbps (float | None): The NNI's planned capacity. Null when none is recorded.
            points (list[GetDataPoiUtilisationResponse200ResultPointsItem]): One point per step, oldest first. A value is
                null where nothing was recorded, never zero.
            current_nni_percent (float | None | Unset): The NNI's busier direction at the latest point, as a percent of
                capacity. Null without a capacity or a latest point.
            current_bng_percent (float | None | Unset): The POI's BNG traffic, busier direction at the latest point, as a
                percent of capacity.
     """

    poi: str
    from_: datetime.datetime
    to: datetime.datetime
    step_seconds: int
    capacity_mbps: float | None
    points: list[GetDataPoiUtilisationResponse200ResultPointsItem]
    current_nni_percent: float | None | Unset = UNSET
    current_bng_percent: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_data_poi_utilisation_response_200_result_points_item import GetDataPoiUtilisationResponse200ResultPointsItem # noqa: PLC0415
        poi = self.poi

        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        step_seconds = self.step_seconds

        capacity_mbps: float | None
        capacity_mbps = self.capacity_mbps

        points = []
        for points_item_data in self.points:
            points_item = points_item_data.to_dict()
            points.append(points_item)



        current_nni_percent: float | None | Unset
        if isinstance(self.current_nni_percent, Unset):
            current_nni_percent = UNSET
        else:
            current_nni_percent = self.current_nni_percent

        current_bng_percent: float | None | Unset
        if isinstance(self.current_bng_percent, Unset):
            current_bng_percent = UNSET
        else:
            current_bng_percent = self.current_bng_percent


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "poi": poi,
            "from": from_,
            "to": to,
            "stepSeconds": step_seconds,
            "capacityMbps": capacity_mbps,
            "points": points,
        })
        if current_nni_percent is not UNSET:
            field_dict["currentNniPercent"] = current_nni_percent
        if current_bng_percent is not UNSET:
            field_dict["currentBngPercent"] = current_bng_percent

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_data_poi_utilisation_response_200_result_points_item import GetDataPoiUtilisationResponse200ResultPointsItem # noqa: PLC0415
        d = dict(src_dict)
        poi = d.pop("poi")

        from_ = datetime.datetime.fromisoformat(d.pop("from"))




        to = datetime.datetime.fromisoformat(d.pop("to"))




        step_seconds = d.pop("stepSeconds")

        def _parse_capacity_mbps(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        capacity_mbps = _parse_capacity_mbps(d.pop("capacityMbps"))


        points = []
        _points = d.pop("points")
        for points_item_data in (_points):
            points_item = GetDataPoiUtilisationResponse200ResultPointsItem.from_dict(points_item_data)



            points.append(points_item)


        def _parse_current_nni_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        current_nni_percent = _parse_current_nni_percent(d.pop("currentNniPercent", UNSET))


        def _parse_current_bng_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        current_bng_percent = _parse_current_bng_percent(d.pop("currentBngPercent", UNSET))


        get_data_poi_utilisation_response_200_result = cls(
            poi=poi,
            from_=from_,
            to=to,
            step_seconds=step_seconds,
            capacity_mbps=capacity_mbps,
            points=points,
            current_nni_percent=current_nni_percent,
            current_bng_percent=current_bng_percent,
        )


        get_data_poi_utilisation_response_200_result.additional_properties = d
        return get_data_poi_utilisation_response_200_result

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
