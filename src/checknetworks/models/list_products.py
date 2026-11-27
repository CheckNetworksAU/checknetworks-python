from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_products_filter import ListProductsFilter
  from ..models.product_result import ProductResult





T = TypeVar("T", bound="ListProducts")



@_attrs_define
class ListProducts:
    """ 
        Attributes:
            query_date_time (str | Unset): Date/Time that the query was made
            query_filter (ListProductsFilter | Unset):
            count (int | Unset): The number of products listed in the results
            results (list[ProductResult] | Unset):
     """

    query_date_time: str | Unset = UNSET
    query_filter: ListProductsFilter | Unset = UNSET
    count: int | Unset = UNSET
    results: list[ProductResult] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_products_filter import ListProductsFilter # noqa: PLC0415
        from ..models.product_result import ProductResult # noqa: PLC0415
        query_date_time = self.query_date_time

        query_filter: dict[str, Any] | Unset = UNSET
        if not isinstance(self.query_filter, Unset):
            query_filter = self.query_filter.to_dict()

        count = self.count

        results: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.results, Unset):
            results = []
            for results_item_data in self.results:
                results_item = results_item_data.to_dict()
                results.append(results_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if query_date_time is not UNSET:
            field_dict["queryDateTime"] = query_date_time
        if query_filter is not UNSET:
            field_dict["queryFilter"] = query_filter
        if count is not UNSET:
            field_dict["count"] = count
        if results is not UNSET:
            field_dict["results"] = results

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_products_filter import ListProductsFilter # noqa: PLC0415
        from ..models.product_result import ProductResult # noqa: PLC0415
        d = dict(src_dict)
        query_date_time = d.pop("queryDateTime", UNSET)

        _query_filter = d.pop("queryFilter", UNSET)
        query_filter: ListProductsFilter | Unset
        if isinstance(_query_filter,  Unset):
            query_filter = UNSET
        else:
            query_filter = ListProductsFilter.from_dict(_query_filter)




        count = d.pop("count", UNSET)

        _results = d.pop("results", UNSET)
        results: list[ProductResult] | Unset = UNSET
        if _results is not UNSET:
            results = []
            for results_item_data in _results:
                results_item = ProductResult.from_dict(results_item_data)



                results.append(results_item)


        list_products = cls(
            query_date_time=query_date_time,
            query_filter=query_filter,
            count=count,
            results=results,
        )


        list_products.additional_properties = d
        return list_products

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
