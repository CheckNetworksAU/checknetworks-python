from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.create_port_bulk_response_201_refused_item import CreatePortBulkResponse201RefusedItem
  from ..models.create_port_bulk_response_201_results_item import CreatePortBulkResponse201ResultsItem





T = TypeVar("T", bound="CreatePortBulkResponse201")



@_attrs_define
class CreatePortBulkResponse201:
    """ 
        Attributes:
            port_group (str): The group reference every port made carries. Example: LNPG-7KQ2XM.
            results (list[CreatePortBulkResponse201ResultsItem]):
            refused (list[CreatePortBulkResponse201RefusedItem]): Numbers refused after the checks passed, by their place in
                `numbers`. Usually empty.
     """

    port_group: str
    results: list[CreatePortBulkResponse201ResultsItem]
    refused: list[CreatePortBulkResponse201RefusedItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_port_bulk_response_201_refused_item import CreatePortBulkResponse201RefusedItem # noqa: PLC0415
        from ..models.create_port_bulk_response_201_results_item import CreatePortBulkResponse201ResultsItem # noqa: PLC0415
        port_group = self.port_group

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)



        refused = []
        for refused_item_data in self.refused:
            refused_item = refused_item_data.to_dict()
            refused.append(refused_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "portGroup": port_group,
            "results": results,
            "refused": refused,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_port_bulk_response_201_refused_item import CreatePortBulkResponse201RefusedItem # noqa: PLC0415
        from ..models.create_port_bulk_response_201_results_item import CreatePortBulkResponse201ResultsItem # noqa: PLC0415
        d = dict(src_dict)
        port_group = d.pop("portGroup")

        results = []
        _results = d.pop("results")
        for results_item_data in (_results):
            results_item = CreatePortBulkResponse201ResultsItem.from_dict(results_item_data)



            results.append(results_item)


        refused = []
        _refused = d.pop("refused")
        for refused_item_data in (_refused):
            refused_item = CreatePortBulkResponse201RefusedItem.from_dict(refused_item_data)



            refused.append(refused_item)


        create_port_bulk_response_201 = cls(
            port_group=port_group,
            results=results,
            refused=refused,
        )


        create_port_bulk_response_201.additional_properties = d
        return create_port_bulk_response_201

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
