from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.scam_block_report_calls import ScamBlockReportCalls
  from ..models.scam_block_report_messages import ScamBlockReportMessages





T = TypeVar("T", bound="ScamBlockReport")



@_attrs_define
class ScamBlockReport:
    """ The scam calls and messages our network blocked on your services in a quarter.

        Attributes:
            quarter (str):  Example: 2026-Q3.
            from_ (datetime.date): The quarter's first day, in Brisbane. Example: 2026-07-01.
            to (datetime.date): The quarter's last day, included, in Brisbane. Example: 2026-09-30.
            complete (bool): False while the quarter is still running, when the figures are the ones so far.
            return_due_at (datetime.datetime): The end of the 20th business day after the quarter, when the return is due.
                Public holidays are not taken off, so the real date is never earlier.
            counted_at (datetime.datetime): When these figures were counted.
            calls (ScamBlockReportCalls): Appendix D, scam calls blocked.
            messages (ScamBlockReportMessages): Appendix E, scam messages blocked.
     """

    quarter: str
    from_: datetime.date
    to: datetime.date
    complete: bool
    return_due_at: datetime.datetime
    counted_at: datetime.datetime
    calls: ScamBlockReportCalls
    messages: ScamBlockReportMessages
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.scam_block_report_calls import ScamBlockReportCalls # noqa: PLC0415
        from ..models.scam_block_report_messages import ScamBlockReportMessages # noqa: PLC0415
        quarter = self.quarter

        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        complete = self.complete

        return_due_at = self.return_due_at.isoformat()

        counted_at = self.counted_at.isoformat()

        calls = self.calls.to_dict()

        messages = self.messages.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "quarter": quarter,
            "from": from_,
            "to": to,
            "complete": complete,
            "returnDueAt": return_due_at,
            "countedAt": counted_at,
            "calls": calls,
            "messages": messages,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.scam_block_report_calls import ScamBlockReportCalls # noqa: PLC0415
        from ..models.scam_block_report_messages import ScamBlockReportMessages # noqa: PLC0415
        d = dict(src_dict)
        quarter = d.pop("quarter")

        from_ = datetime.date.fromisoformat(d.pop("from"))




        to = datetime.date.fromisoformat(d.pop("to"))




        complete = d.pop("complete")

        return_due_at = datetime.datetime.fromisoformat(d.pop("returnDueAt"))




        counted_at = datetime.datetime.fromisoformat(d.pop("countedAt"))




        calls = ScamBlockReportCalls.from_dict(d.pop("calls"))




        messages = ScamBlockReportMessages.from_dict(d.pop("messages"))




        scam_block_report = cls(
            quarter=quarter,
            from_=from_,
            to=to,
            complete=complete,
            return_due_at=return_due_at,
            counted_at=counted_at,
            calls=calls,
            messages=messages,
        )


        scam_block_report.additional_properties = d
        return scam_block_report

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
