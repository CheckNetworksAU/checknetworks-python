from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.number_bulk_job_results_item_status import check_number_bulk_job_results_item_status
from ..models.number_bulk_job_results_item_status import NumberBulkJobResultsItemStatus
from typing import cast






T = TypeVar("T", bound="NumberBulkJobResultsItem")



@_attrs_define
class NumberBulkJobResultsItem:
    """ 
        Attributes:
            number (str):  Example: 61299999999.
            status (NumberBulkJobResultsItemStatus):
            reason (None | str): Why it was skipped or failed; null when done. Example: This Number Is Suspended By Check
                Networks; Contact Support To Lift It.
     """

    number: str
    status: NumberBulkJobResultsItemStatus
    reason: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        number = self.number

        status: str = self.status

        reason: None | str
        reason = self.reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "number": number,
            "status": status,
            "reason": reason,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        number = d.pop("number")

        status = check_number_bulk_job_results_item_status(d.pop("status"))




        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))


        number_bulk_job_results_item = cls(
            number=number,
            status=status,
            reason=reason,
        )


        number_bulk_job_results_item.additional_properties = d
        return number_bulk_job_results_item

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
