from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.fibre_uplift_response import FibreUpliftResponse





T = TypeVar("T", bound="GetLocationsResponse200")



@_attrs_define
class GetLocationsResponse200:
    """ 
        Attributes:
            results (FibreUpliftResponse | Unset):
     """

    results: FibreUpliftResponse | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.fibre_uplift_response import FibreUpliftResponse # noqa: PLC0415
        results: dict[str, Any] | Unset = UNSET
        if not isinstance(self.results, Unset):
            results = self.results.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if results is not UNSET:
            field_dict["results"] = results

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fibre_uplift_response import FibreUpliftResponse # noqa: PLC0415
        d = dict(src_dict)
        _results = d.pop("results", UNSET)
        results: FibreUpliftResponse | Unset
        if isinstance(_results,  Unset):
            results = UNSET
        else:
            results = FibreUpliftResponse.from_dict(_results)




        get_locations_response_200 = cls(
            results=results,
        )


        get_locations_response_200.additional_properties = d
        return get_locations_response_200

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
