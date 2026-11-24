from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.ticket_fault_test_ref_kind import check_ticket_fault_test_ref_kind
from ..models.ticket_fault_test_ref_kind import TicketFaultTestRefKind
from typing import cast






T = TypeVar("T", bound="TicketFaultTestRef")



@_attrs_define
class TicketFaultTestRef:
    """ A test or health check linked to a fault ticket.

        Attributes:
            ref (str): The test's id (`GET /nbn/diagnostics/{id}`) or the health check's `hrId`.
            kind (TicketFaultTestRefKind):
     """

    ref: str
    kind: TicketFaultTestRefKind
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        ref = self.ref

        kind: str = self.kind


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "ref": ref,
            "kind": kind,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ref = d.pop("ref")

        kind = check_ticket_fault_test_ref_kind(d.pop("kind"))




        ticket_fault_test_ref = cls(
            ref=ref,
            kind=kind,
        )


        ticket_fault_test_ref.additional_properties = d
        return ticket_fault_test_ref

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
