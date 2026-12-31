from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.tickets_summary_by_category import TicketsSummaryByCategory
  from ..models.tickets_summary_by_priority import TicketsSummaryByPriority
  from ..models.tickets_summary_by_status import TicketsSummaryByStatus
  from ..models.tickets_summary_csat import TicketsSummaryCsat
  from ..models.tickets_summary_first_contact import TicketsSummaryFirstContact
  from ..models.tickets_summary_volume_by_month_item import TicketsSummaryVolumeByMonthItem





T = TypeVar("T", bound="TicketsSummary")



@_attrs_define
class TicketsSummary:
    """ The ticket report's figures over a range, as the portal's Support Reports page shows them.

        Attributes:
            from_ (datetime.date):  Example: 2026-08-23.
            to (datetime.date):  Example: 2026-11-21.
            total (int): Tickets raised in the range.
            open_ (int): Of those, the ones still `open` or `pending`.
            complaints (int): Of those, the complaints.
            inaccurate_sales (int): Of the complaints, the ones marked as inaccurate information at sale.
            by_status (TicketsSummaryByStatus): Tickets by status, every status listed, zeros included. Example: {'open': 4,
                'pending': 1, 'resolved': 12, 'closed': 3}.
            by_priority (TicketsSummaryByPriority): Tickets by priority, every priority listed, zeros included. Example:
                {'low': 2, 'normal': 14, 'high': 3, 'urgent': 1}.
            by_category (TicketsSummaryByCategory): Tickets by category, every category listed, zeros included. Example:
                {'billing': 5, 'technical': 11, 'general': 4}.
            volume_by_month (list[TicketsSummaryVolumeByMonthItem]): Tickets raised each month of the range, oldest first,
                months with none included.
            first_response_met_percent (int | None): The percentage of tickets with a first response that had it by the
                target. Null when none in range had both. Example: 92.
            resolution_met_percent (int | None): The percentage of resolved tickets resolved by the target. Null when none
                in range had both. Example: 85.
            average_first_response_minutes (int | None): The average minutes from raising a ticket to our first response,
                over the tickets that had one.
            average_resolution_minutes (int | None): The average minutes from raising a ticket to its resolution, over the
                resolved ones.
            csat (TicketsSummaryCsat):
            first_contact (TicketsSummaryFirstContact): Your end users' enquiries that were resolved at first contact: with
                one reply, and never reopened. One resolved with no reply on it counts by its `resolvedAtFirstContact`, and is
                left out when that is null. Complaints, and `technical` and `life_threatening` tickets, are not counted.
     """

    from_: datetime.date
    to: datetime.date
    total: int
    open_: int
    complaints: int
    inaccurate_sales: int
    by_status: TicketsSummaryByStatus
    by_priority: TicketsSummaryByPriority
    by_category: TicketsSummaryByCategory
    volume_by_month: list[TicketsSummaryVolumeByMonthItem]
    first_response_met_percent: int | None
    resolution_met_percent: int | None
    average_first_response_minutes: int | None
    average_resolution_minutes: int | None
    csat: TicketsSummaryCsat
    first_contact: TicketsSummaryFirstContact
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.tickets_summary_by_category import TicketsSummaryByCategory # noqa: PLC0415
        from ..models.tickets_summary_by_priority import TicketsSummaryByPriority # noqa: PLC0415
        from ..models.tickets_summary_by_status import TicketsSummaryByStatus # noqa: PLC0415
        from ..models.tickets_summary_csat import TicketsSummaryCsat # noqa: PLC0415
        from ..models.tickets_summary_first_contact import TicketsSummaryFirstContact # noqa: PLC0415
        from ..models.tickets_summary_volume_by_month_item import TicketsSummaryVolumeByMonthItem # noqa: PLC0415
        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        total = self.total

        open_ = self.open_

        complaints = self.complaints

        inaccurate_sales = self.inaccurate_sales

        by_status = self.by_status.to_dict()

        by_priority = self.by_priority.to_dict()

        by_category = self.by_category.to_dict()

        volume_by_month = []
        for volume_by_month_item_data in self.volume_by_month:
            volume_by_month_item = volume_by_month_item_data.to_dict()
            volume_by_month.append(volume_by_month_item)



        first_response_met_percent: int | None
        first_response_met_percent = self.first_response_met_percent

        resolution_met_percent: int | None
        resolution_met_percent = self.resolution_met_percent

        average_first_response_minutes: int | None
        average_first_response_minutes = self.average_first_response_minutes

        average_resolution_minutes: int | None
        average_resolution_minutes = self.average_resolution_minutes

        csat = self.csat.to_dict()

        first_contact = self.first_contact.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "from": from_,
            "to": to,
            "total": total,
            "open": open_,
            "complaints": complaints,
            "inaccurateSales": inaccurate_sales,
            "byStatus": by_status,
            "byPriority": by_priority,
            "byCategory": by_category,
            "volumeByMonth": volume_by_month,
            "firstResponseMetPercent": first_response_met_percent,
            "resolutionMetPercent": resolution_met_percent,
            "averageFirstResponseMinutes": average_first_response_minutes,
            "averageResolutionMinutes": average_resolution_minutes,
            "csat": csat,
            "firstContact": first_contact,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tickets_summary_by_category import TicketsSummaryByCategory # noqa: PLC0415
        from ..models.tickets_summary_by_priority import TicketsSummaryByPriority # noqa: PLC0415
        from ..models.tickets_summary_by_status import TicketsSummaryByStatus # noqa: PLC0415
        from ..models.tickets_summary_csat import TicketsSummaryCsat # noqa: PLC0415
        from ..models.tickets_summary_first_contact import TicketsSummaryFirstContact # noqa: PLC0415
        from ..models.tickets_summary_volume_by_month_item import TicketsSummaryVolumeByMonthItem # noqa: PLC0415
        d = dict(src_dict)
        from_ = datetime.date.fromisoformat(d.pop("from"))




        to = datetime.date.fromisoformat(d.pop("to"))




        total = d.pop("total")

        open_ = d.pop("open")

        complaints = d.pop("complaints")

        inaccurate_sales = d.pop("inaccurateSales")

        by_status = TicketsSummaryByStatus.from_dict(d.pop("byStatus"))




        by_priority = TicketsSummaryByPriority.from_dict(d.pop("byPriority"))




        by_category = TicketsSummaryByCategory.from_dict(d.pop("byCategory"))




        volume_by_month = []
        _volume_by_month = d.pop("volumeByMonth")
        for volume_by_month_item_data in (_volume_by_month):
            volume_by_month_item = TicketsSummaryVolumeByMonthItem.from_dict(volume_by_month_item_data)



            volume_by_month.append(volume_by_month_item)


        def _parse_first_response_met_percent(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        first_response_met_percent = _parse_first_response_met_percent(d.pop("firstResponseMetPercent"))


        def _parse_resolution_met_percent(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        resolution_met_percent = _parse_resolution_met_percent(d.pop("resolutionMetPercent"))


        def _parse_average_first_response_minutes(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        average_first_response_minutes = _parse_average_first_response_minutes(d.pop("averageFirstResponseMinutes"))


        def _parse_average_resolution_minutes(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        average_resolution_minutes = _parse_average_resolution_minutes(d.pop("averageResolutionMinutes"))


        csat = TicketsSummaryCsat.from_dict(d.pop("csat"))




        first_contact = TicketsSummaryFirstContact.from_dict(d.pop("firstContact"))




        tickets_summary = cls(
            from_=from_,
            to=to,
            total=total,
            open_=open_,
            complaints=complaints,
            inaccurate_sales=inaccurate_sales,
            by_status=by_status,
            by_priority=by_priority,
            by_category=by_category,
            volume_by_month=volume_by_month,
            first_response_met_percent=first_response_met_percent,
            resolution_met_percent=resolution_met_percent,
            average_first_response_minutes=average_first_response_minutes,
            average_resolution_minutes=average_resolution_minutes,
            csat=csat,
            first_contact=first_contact,
        )


        tickets_summary.additional_properties = d
        return tickets_summary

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
