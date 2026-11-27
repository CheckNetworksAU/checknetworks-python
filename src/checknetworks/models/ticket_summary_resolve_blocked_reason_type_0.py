from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.ticket_summary_resolve_blocked_reason_type_0_code import check_ticket_summary_resolve_blocked_reason_type_0_code
from ..models.ticket_summary_resolve_blocked_reason_type_0_code import TicketSummaryResolveBlockedReasonType0Code
from typing import cast






T = TypeVar("T", bound="TicketSummaryResolveBlockedReasonType0")



@_attrs_define
class TicketSummaryResolveBlockedReasonType0:
    """ Why the ticket cannot be resolved now. Null when it can. A refused resolve answers 422 with the same `code`.

        Attributes:
            code (TicketSummaryResolveBlockedReasonType0Code):
            message (str):
     """

    code: TicketSummaryResolveBlockedReasonType0Code
    message: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        code: str = self.code

        message = self.message


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "code": code,
            "message": message,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = check_ticket_summary_resolve_blocked_reason_type_0_code(d.pop("code"))




        message = d.pop("message")

        ticket_summary_resolve_blocked_reason_type_0 = cls(
            code=code,
            message=message,
        )


        ticket_summary_resolve_blocked_reason_type_0.additional_properties = d
        return ticket_summary_resolve_blocked_reason_type_0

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
