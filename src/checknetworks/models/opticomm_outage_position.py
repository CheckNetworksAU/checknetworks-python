from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="OpticommOutagePosition")



@_attrs_define
class OpticommOutagePosition:
    """ The carrier's own npis-networkoutage position answer for a service. It is upstream's `NoOutage`, `CurrentOutage` or
    `FutureOutage` body, verbatim. A service with no outage carries only `currentOutage: false`. The id arrays appear
    only when the carrier sends them.

        Attributes:
            current_outage (bool | Unset):  Example: False.
            planned_outage_ids (list[str] | Unset):
            unplanned_outage_ids (list[str] | Unset):
     """

    current_outage: bool | Unset = UNSET
    planned_outage_ids: list[str] | Unset = UNSET
    unplanned_outage_ids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        current_outage = self.current_outage

        planned_outage_ids: list[str] | Unset = UNSET
        if not isinstance(self.planned_outage_ids, Unset):
            planned_outage_ids = self.planned_outage_ids



        unplanned_outage_ids: list[str] | Unset = UNSET
        if not isinstance(self.unplanned_outage_ids, Unset):
            unplanned_outage_ids = self.unplanned_outage_ids




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if current_outage is not UNSET:
            field_dict["currentOutage"] = current_outage
        if planned_outage_ids is not UNSET:
            field_dict["plannedOutageIds"] = planned_outage_ids
        if unplanned_outage_ids is not UNSET:
            field_dict["unplannedOutageIds"] = unplanned_outage_ids

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        current_outage = d.pop("currentOutage", UNSET)

        planned_outage_ids = cast(list[str], d.pop("plannedOutageIds", UNSET))


        unplanned_outage_ids = cast(list[str], d.pop("unplannedOutageIds", UNSET))


        opticomm_outage_position = cls(
            current_outage=current_outage,
            planned_outage_ids=planned_outage_ids,
            unplanned_outage_ids=unplanned_outage_ids,
        )


        opticomm_outage_position.additional_properties = d
        return opticomm_outage_position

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
