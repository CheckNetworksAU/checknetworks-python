from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="XeroStatusCounts")



@_attrs_define
class XeroStatusCounts:
    """ How many end-user ledger entries are in each state.

        Attributes:
            pushed (int): In Xero.
            waiting (int): Not tried yet. The nightly push, or Send Now, sends them.
            unmatched (int): Waiting on a Xero contact for the end user. Link one with Link Xero Contact.
            partial (int): Sent in part: the next push finishes them.
            failed (int): Xero refused them. `reason` on each says why; the next push tries again.
     """

    pushed: int
    waiting: int
    unmatched: int
    partial: int
    failed: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        pushed = self.pushed

        waiting = self.waiting

        unmatched = self.unmatched

        partial = self.partial

        failed = self.failed


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "pushed": pushed,
            "waiting": waiting,
            "unmatched": unmatched,
            "partial": partial,
            "failed": failed,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pushed = d.pop("pushed")

        waiting = d.pop("waiting")

        unmatched = d.pop("unmatched")

        partial = d.pop("partial")

        failed = d.pop("failed")

        xero_status_counts = cls(
            pushed=pushed,
            waiting=waiting,
            unmatched=unmatched,
            partial=partial,
            failed=failed,
        )


        xero_status_counts.additional_properties = d
        return xero_status_counts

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
