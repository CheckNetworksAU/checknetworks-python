from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.bulk_create_caller_id_authorisations_response_201_refused_item import BulkCreateCallerIdAuthorisationsResponse201RefusedItem
  from ..models.caller_id_authorisation import CallerIdAuthorisation





T = TypeVar("T", bound="BulkCreateCallerIdAuthorisationsResponse201")



@_attrs_define
class BulkCreateCallerIdAuthorisationsResponse201:
    """ 
        Attributes:
            results (list[CallerIdAuthorisation]): One per number, your `numbers` first and then each range's numbers, in
                order.
            refused (list[BulkCreateCallerIdAuthorisationsResponse201RefusedItem]): Numbers refused after the checks passed,
                because another request for the number arrived in between. Usually empty.
     """

    results: list[CallerIdAuthorisation]
    refused: list[BulkCreateCallerIdAuthorisationsResponse201RefusedItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.bulk_create_caller_id_authorisations_response_201_refused_item import BulkCreateCallerIdAuthorisationsResponse201RefusedItem # noqa: PLC0415
        from ..models.caller_id_authorisation import CallerIdAuthorisation # noqa: PLC0415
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
            "results": results,
            "refused": refused,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bulk_create_caller_id_authorisations_response_201_refused_item import BulkCreateCallerIdAuthorisationsResponse201RefusedItem # noqa: PLC0415
        from ..models.caller_id_authorisation import CallerIdAuthorisation # noqa: PLC0415
        d = dict(src_dict)
        results = []
        _results = d.pop("results")
        for results_item_data in (_results):
            results_item = CallerIdAuthorisation.from_dict(results_item_data)



            results.append(results_item)


        refused = []
        _refused = d.pop("refused")
        for refused_item_data in (_refused):
            refused_item = BulkCreateCallerIdAuthorisationsResponse201RefusedItem.from_dict(refused_item_data)



            refused.append(refused_item)


        bulk_create_caller_id_authorisations_response_201 = cls(
            results=results,
            refused=refused,
        )


        bulk_create_caller_id_authorisations_response_201.additional_properties = d
        return bulk_create_caller_id_authorisations_response_201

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
