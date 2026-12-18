from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.transit_blackhole import TransitBlackhole





T = TypeVar("T", bound="ListTransitBlackholesResponse200")



@_attrs_define
class ListTransitBlackholesResponse200:
    """ 
        Attributes:
            total (int):
            page (int):
            per_page (int):
            limit (int): The most blackholes the service may hold at once, whoever placed them. A blackhole past it is
                refused with `limit_reached`. Example: 10.
            max_expires_in_hours (int): The longest `expiresInHours` a blackhole on the service may ask for. A longer one is
                refused. Example: 24.
            results (list[TransitBlackhole]):
     """

    total: int
    page: int
    per_page: int
    limit: int
    max_expires_in_hours: int
    results: list[TransitBlackhole]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.transit_blackhole import TransitBlackhole # noqa: PLC0415
        total = self.total

        page = self.page

        per_page = self.per_page

        limit = self.limit

        max_expires_in_hours = self.max_expires_in_hours

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "total": total,
            "page": page,
            "perPage": per_page,
            "limit": limit,
            "maxExpiresInHours": max_expires_in_hours,
            "results": results,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.transit_blackhole import TransitBlackhole # noqa: PLC0415
        d = dict(src_dict)
        total = d.pop("total")

        page = d.pop("page")

        per_page = d.pop("perPage")

        limit = d.pop("limit")

        max_expires_in_hours = d.pop("maxExpiresInHours")

        results = []
        _results = d.pop("results")
        for results_item_data in (_results):
            results_item = TransitBlackhole.from_dict(results_item_data)



            results.append(results_item)


        list_transit_blackholes_response_200 = cls(
            total=total,
            page=page,
            per_page=per_page,
            limit=limit,
            max_expires_in_hours=max_expires_in_hours,
            results=results,
        )


        list_transit_blackholes_response_200.additional_properties = d
        return list_transit_blackholes_response_200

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
