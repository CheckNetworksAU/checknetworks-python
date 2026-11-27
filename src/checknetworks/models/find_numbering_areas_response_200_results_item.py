from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="FindNumberingAreasResponse200ResultsItem")



@_attrs_define
class FindNumberingAreasResponse200ResultsItem:
    """ 
        Attributes:
            szu (str): The area, as `GET /numbers/available` takes it. Example: Brisbane.
            percent_match (float): How well the area matches the address, in percent. Example: 100.
     """

    szu: str
    percent_match: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        szu = self.szu

        percent_match = self.percent_match


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "szu": szu,
            "percentMatch": percent_match,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        szu = d.pop("szu")

        percent_match = d.pop("percentMatch")

        find_numbering_areas_response_200_results_item = cls(
            szu=szu,
            percent_match=percent_match,
        )


        find_numbering_areas_response_200_results_item.additional_properties = d
        return find_numbering_areas_response_200_results_item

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
