from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_retail_plan_response_200_result_draft_drift_type_0_examples_item import GetRetailPlanResponse200ResultDraftDriftType0ExamplesItem





T = TypeVar("T", bound="GetRetailPlanResponse200ResultDraftDriftType0")



@_attrs_define
class GetRetailPlanResponse200ResultDraftDriftType0:
    """ 
        Attributes:
            below_cost (int | Unset): Prefixes that sell below their buy rate.
            below_floor (int | Unset): Prefixes that sell above cost but below the margin floor.
            orphaned (int | Unset): Prefixes with no buy rate in the deck.
            acknowledgement_needed (bool | Unset): True when publishing needs `acknowledgeDrift: true`. That is when some
                prefix is below cost or below the floor.
            examples (list[GetRetailPlanResponse200ResultDraftDriftType0ExamplesItem] | Unset): Up to 10 of the prefixes.
     """

    below_cost: int | Unset = UNSET
    below_floor: int | Unset = UNSET
    orphaned: int | Unset = UNSET
    acknowledgement_needed: bool | Unset = UNSET
    examples: list[GetRetailPlanResponse200ResultDraftDriftType0ExamplesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_retail_plan_response_200_result_draft_drift_type_0_examples_item import GetRetailPlanResponse200ResultDraftDriftType0ExamplesItem # noqa: PLC0415
        below_cost = self.below_cost

        below_floor = self.below_floor

        orphaned = self.orphaned

        acknowledgement_needed = self.acknowledgement_needed

        examples: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.examples, Unset):
            examples = []
            for examples_item_data in self.examples:
                examples_item = examples_item_data.to_dict()
                examples.append(examples_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if below_cost is not UNSET:
            field_dict["belowCost"] = below_cost
        if below_floor is not UNSET:
            field_dict["belowFloor"] = below_floor
        if orphaned is not UNSET:
            field_dict["orphaned"] = orphaned
        if acknowledgement_needed is not UNSET:
            field_dict["acknowledgementNeeded"] = acknowledgement_needed
        if examples is not UNSET:
            field_dict["examples"] = examples

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_retail_plan_response_200_result_draft_drift_type_0_examples_item import GetRetailPlanResponse200ResultDraftDriftType0ExamplesItem # noqa: PLC0415
        d = dict(src_dict)
        below_cost = d.pop("belowCost", UNSET)

        below_floor = d.pop("belowFloor", UNSET)

        orphaned = d.pop("orphaned", UNSET)

        acknowledgement_needed = d.pop("acknowledgementNeeded", UNSET)

        _examples = d.pop("examples", UNSET)
        examples: list[GetRetailPlanResponse200ResultDraftDriftType0ExamplesItem] | Unset = UNSET
        if _examples is not UNSET:
            examples = []
            for examples_item_data in _examples:
                examples_item = GetRetailPlanResponse200ResultDraftDriftType0ExamplesItem.from_dict(examples_item_data)



                examples.append(examples_item)


        get_retail_plan_response_200_result_draft_drift_type_0 = cls(
            below_cost=below_cost,
            below_floor=below_floor,
            orphaned=orphaned,
            acknowledgement_needed=acknowledgement_needed,
            examples=examples,
        )


        get_retail_plan_response_200_result_draft_drift_type_0.additional_properties = d
        return get_retail_plan_response_200_result_draft_drift_type_0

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
