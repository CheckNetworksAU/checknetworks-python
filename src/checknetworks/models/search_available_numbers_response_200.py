from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.number_offer import NumberOffer





T = TypeVar("T", bound="SearchAvailableNumbersResponse200")



@_attrs_define
class SearchAvailableNumbersResponse200:
    """ 
        Attributes:
            type_ (str):
            szu (None | str):
            block_size (int):
            blocks_in_stock (int | None): How many complete blocks we hold; null for a single-number search.
            results (list[NumberOffer]):
     """

    type_: str
    szu: None | str
    block_size: int
    blocks_in_stock: int | None
    results: list[NumberOffer]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.number_offer import NumberOffer # noqa: PLC0415
        type_ = self.type_

        szu: None | str
        szu = self.szu

        block_size = self.block_size

        blocks_in_stock: int | None
        blocks_in_stock = self.blocks_in_stock

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "szu": szu,
            "blockSize": block_size,
            "blocksInStock": blocks_in_stock,
            "results": results,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.number_offer import NumberOffer # noqa: PLC0415
        d = dict(src_dict)
        type_ = d.pop("type")

        def _parse_szu(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        szu = _parse_szu(d.pop("szu"))


        block_size = d.pop("blockSize")

        def _parse_blocks_in_stock(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        blocks_in_stock = _parse_blocks_in_stock(d.pop("blocksInStock"))


        results = []
        _results = d.pop("results")
        for results_item_data in (_results):
            results_item = NumberOffer.from_dict(results_item_data)



            results.append(results_item)


        search_available_numbers_response_200 = cls(
            type_=type_,
            szu=szu,
            block_size=block_size,
            blocks_in_stock=blocks_in_stock,
            results=results,
        )


        search_available_numbers_response_200.additional_properties = d
        return search_available_numbers_response_200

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
