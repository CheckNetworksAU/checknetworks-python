from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.tickets_summary_first_contact_reasons_item import TicketsSummaryFirstContactReasonsItem





T = TypeVar("T", bound="TicketsSummaryFirstContact")



@_attrs_define
class TicketsSummaryFirstContact:
    """ Your end users' enquiries that were resolved at first contact: with one reply, and never reopened. One resolved with
    no reply on it counts by its `resolvedAtFirstContact`, and is left out when that is null. Complaints, and
    `technical` and `life_threatening` tickets, are not counted.

        Attributes:
            measured (int): Resolved enquiries raised in the range that have a reply, or a `resolvedAtFirstContact` answer.
            resolved (int): Of those, the ones resolved at first contact.
            percent (int | None): The percentage resolved at first contact. Null when none were measured. Example: 78.
            reasons (list[TicketsSummaryFirstContactReasonsItem]): Why the others were not, by reason.
     """

    measured: int
    resolved: int
    percent: int | None
    reasons: list[TicketsSummaryFirstContactReasonsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.tickets_summary_first_contact_reasons_item import TicketsSummaryFirstContactReasonsItem # noqa: PLC0415
        measured = self.measured

        resolved = self.resolved

        percent: int | None
        percent = self.percent

        reasons = []
        for reasons_item_data in self.reasons:
            reasons_item = reasons_item_data.to_dict()
            reasons.append(reasons_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "measured": measured,
            "resolved": resolved,
            "percent": percent,
            "reasons": reasons,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tickets_summary_first_contact_reasons_item import TicketsSummaryFirstContactReasonsItem # noqa: PLC0415
        d = dict(src_dict)
        measured = d.pop("measured")

        resolved = d.pop("resolved")

        def _parse_percent(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        percent = _parse_percent(d.pop("percent"))


        reasons = []
        _reasons = d.pop("reasons")
        for reasons_item_data in (_reasons):
            reasons_item = TicketsSummaryFirstContactReasonsItem.from_dict(reasons_item_data)



            reasons.append(reasons_item)


        tickets_summary_first_contact = cls(
            measured=measured,
            resolved=resolved,
            percent=percent,
            reasons=reasons,
        )


        tickets_summary_first_contact.additional_properties = d
        return tickets_summary_first_contact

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
