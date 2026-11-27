from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.related_cell_group_overall_status import check_related_cell_group_overall_status
from ..models.related_cell_group_overall_status import RelatedCellGroupOverallStatus
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="RelatedCellGroup")



@_attrs_define
class RelatedCellGroup:
    """ 
        Attributes:
            overall_status (RelatedCellGroupOverallStatus | Unset): Provides an indication of the performance of cells on
                the tower that the Network Termination Device (NTD) is provisioned to, measured across a rolling 7 days. Valid
                values: No Issue Detected, Potential Issue Detected, Issue Detected. Example: No Issue Detected.
     """

    overall_status: RelatedCellGroupOverallStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        overall_status: str | Unset = UNSET
        if not isinstance(self.overall_status, Unset):
            overall_status = self.overall_status



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if overall_status is not UNSET:
            field_dict["overallStatus"] = overall_status

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _overall_status = d.pop("overallStatus", UNSET)
        overall_status: RelatedCellGroupOverallStatus | Unset
        if isinstance(_overall_status,  Unset):
            overall_status = UNSET
        else:
            overall_status = check_related_cell_group_overall_status(_overall_status)




        related_cell_group = cls(
            overall_status=overall_status,
        )


        related_cell_group.additional_properties = d
        return related_cell_group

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
