from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..types import File, FileTypes
from ..types import UNSET, Unset
from io import BytesIO
from typing import cast

if TYPE_CHECKING:
  from ..models.bulk_create_caller_id_authorisations_body_ranges_item import BulkCreateCallerIdAuthorisationsBodyRangesItem





T = TypeVar("T", bound="BulkCreateCallerIdAuthorisationsBody")



@_attrs_define
class BulkCreateCallerIdAuthorisationsBody:
    """ 
        Attributes:
            reason (str): Why you need to present these numbers.
            evidence (File): Proof you may use every number. PDF, PNG or JPEG, up to 8 MB.
            numbers (list[str] | Unset): Numbers, each as `POST /caller-id-authorisations` takes `number`.
            ranges (list[BulkCreateCallerIdAuthorisationsBodyRangesItem] | Unset): Runs of numbers, from the first to the
                last, both included.
     """

    reason: str
    evidence: File
    numbers: list[str] | Unset = UNSET
    ranges: list[BulkCreateCallerIdAuthorisationsBodyRangesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.bulk_create_caller_id_authorisations_body_ranges_item import BulkCreateCallerIdAuthorisationsBodyRangesItem # noqa: PLC0415
        reason = self.reason

        evidence = self.evidence.to_tuple()


        numbers: list[str] | Unset = UNSET
        if not isinstance(self.numbers, Unset):
            numbers = self.numbers



        ranges: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.ranges, Unset):
            ranges = []
            for ranges_item_data in self.ranges:
                ranges_item = ranges_item_data.to_dict()
                ranges.append(ranges_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "reason": reason,
            "evidence": evidence,
        })
        if numbers is not UNSET:
            field_dict["numbers"] = numbers
        if ranges is not UNSET:
            field_dict["ranges"] = ranges

        return field_dict


    def to_multipart(self) -> types.RequestFiles:
        from ..models.bulk_create_caller_id_authorisations_body_ranges_item import BulkCreateCallerIdAuthorisationsBodyRangesItem # noqa: PLC0415
        files: types.RequestFiles = []

        files.append(("reason", (None, str(self.reason).encode(), "text/plain")))



        files.append(("evidence", self.evidence.to_tuple()))



        if not isinstance(self.numbers, Unset):
            for numbers_item_element in self.numbers:
                files.append(("numbers", (None, str(numbers_item_element).encode(), "text/plain")))




        if not isinstance(self.ranges, Unset):
            for ranges_item_element in self.ranges:
                files.append(("ranges", (None, json.dumps( ranges_item_element.to_dict()).encode(), "application/json")))





        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))



        return files


    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bulk_create_caller_id_authorisations_body_ranges_item import BulkCreateCallerIdAuthorisationsBodyRangesItem # noqa: PLC0415
        d = dict(src_dict)
        reason = d.pop("reason")

        evidence = File(
             payload = BytesIO(d.pop("evidence"))
        )




        numbers = cast(list[str], d.pop("numbers", UNSET))


        _ranges = d.pop("ranges", UNSET)
        ranges: list[BulkCreateCallerIdAuthorisationsBodyRangesItem] | Unset = UNSET
        if _ranges is not UNSET:
            ranges = []
            for ranges_item_data in _ranges:
                ranges_item = BulkCreateCallerIdAuthorisationsBodyRangesItem.from_dict(ranges_item_data)



                ranges.append(ranges_item)


        bulk_create_caller_id_authorisations_body = cls(
            reason=reason,
            evidence=evidence,
            numbers=numbers,
            ranges=ranges,
        )


        bulk_create_caller_id_authorisations_body.additional_properties = d
        return bulk_create_caller_id_authorisations_body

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
