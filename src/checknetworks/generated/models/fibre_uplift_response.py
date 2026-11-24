from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.fibre_uplift_filters import FibreUpliftFilters
  from ..models.fibre_uplift_locations import FibreUpliftLocations





T = TypeVar("T", bound="FibreUpliftResponse")



@_attrs_define
class FibreUpliftResponse:
    """ 
        Attributes:
            query_date_time (str | Unset): Time the query was processed by the server.
            filter_ (FibreUpliftFilters | Unset):
            locations (list[FibreUpliftLocations] | Unset):
     """

    query_date_time: str | Unset = UNSET
    filter_: FibreUpliftFilters | Unset = UNSET
    locations: list[FibreUpliftLocations] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.fibre_uplift_filters import FibreUpliftFilters # noqa: PLC0415
        from ..models.fibre_uplift_locations import FibreUpliftLocations # noqa: PLC0415
        query_date_time = self.query_date_time

        filter_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.filter_, Unset):
            filter_ = self.filter_.to_dict()

        locations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.locations, Unset):
            locations = []
            for locations_item_data in self.locations:
                locations_item = locations_item_data.to_dict()
                locations.append(locations_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if query_date_time is not UNSET:
            field_dict["queryDateTime"] = query_date_time
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if locations is not UNSET:
            field_dict["locations"] = locations

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fibre_uplift_filters import FibreUpliftFilters # noqa: PLC0415
        from ..models.fibre_uplift_locations import FibreUpliftLocations # noqa: PLC0415
        d = dict(src_dict)
        query_date_time = d.pop("queryDateTime", UNSET)

        _filter_ = d.pop("filter", UNSET)
        filter_: FibreUpliftFilters | Unset
        if isinstance(_filter_,  Unset):
            filter_ = UNSET
        else:
            filter_ = FibreUpliftFilters.from_dict(_filter_)




        _locations = d.pop("locations", UNSET)
        locations: list[FibreUpliftLocations] | Unset = UNSET
        if _locations is not UNSET:
            locations = []
            for locations_item_data in _locations:
                locations_item = FibreUpliftLocations.from_dict(locations_item_data)



                locations.append(locations_item)


        fibre_uplift_response = cls(
            query_date_time=query_date_time,
            filter_=filter_,
            locations=locations,
        )


        fibre_uplift_response.additional_properties = d
        return fibre_uplift_response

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
