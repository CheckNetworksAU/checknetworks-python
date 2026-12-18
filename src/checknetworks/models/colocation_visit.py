from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.colocation_visit_status import check_colocation_visit_status
from ..models.colocation_visit_status import ColocationVisitStatus
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.colocation_visit_visitors_item import ColocationVisitVisitorsItem





T = TypeVar("T", bound="ColocationVisit")



@_attrs_define
class ColocationVisit:
    """ A site visit to one of your colocation services: who is coming, the day and the window they arrive in, on the site's
    Brisbane clock, and where we are with it. We raise a `site_visit` ticket for each one, and approve or decline it
    there. Visits are supervised, and each visitor needs photo ID that matches the name on your list.

        Attributes:
            id (UUID): The visit's id.
            service_id (UUID): The colocation service it is for, as `GET /colocation/services/{id}` takes it.
            service_number (str): The service's number, as the portal and your invoices show it.
            status (ColocationVisitStatus): `requested` until we decide it; then `approved` or `declined`. `withdrawn` when
                you withdrew it.
            visit_date (datetime.date): The day of the visit, on the site's clock. Example: 2027-01-12.
            arrive_from (str): The start of the arrival window, HH:MM on the 24-hour clock. Example: 09:00.
            arrive_to (str): The end of the arrival window, HH:MM on the 24-hour clock. Example: 11:00.
            time_zone (str): The clock the date and window are on. Always Australia/Brisbane. Example: Australia/Brisbane.
            reason (str): Why you are visiting.
            visitors (list[ColocationVisitVisitorsItem]): The people coming, from the service's authorised people list.
            ticket_reference (None | str): The `site_visit` ticket we raised for it, as `GET /tickets/{reference}` takes it.
                Example: TKT-000123.
            decline_reason (None | str): Why we declined it. Null unless declined.
            requested_at (datetime.datetime | None):
            decided_at (datetime.datetime | None): When we approved or declined it.
            withdrawn_at (datetime.datetime | None): When you withdrew it.
     """

    id: UUID
    service_id: UUID
    service_number: str
    status: ColocationVisitStatus
    visit_date: datetime.date
    arrive_from: str
    arrive_to: str
    time_zone: str
    reason: str
    visitors: list[ColocationVisitVisitorsItem]
    ticket_reference: None | str
    decline_reason: None | str
    requested_at: datetime.datetime | None
    decided_at: datetime.datetime | None
    withdrawn_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.colocation_visit_visitors_item import ColocationVisitVisitorsItem # noqa: PLC0415
        id = str(self.id)

        service_id = str(self.service_id)

        service_number = self.service_number

        status: str = self.status

        visit_date = self.visit_date.isoformat()

        arrive_from = self.arrive_from

        arrive_to = self.arrive_to

        time_zone = self.time_zone

        reason = self.reason

        visitors = []
        for visitors_item_data in self.visitors:
            visitors_item = visitors_item_data.to_dict()
            visitors.append(visitors_item)



        ticket_reference: None | str
        ticket_reference = self.ticket_reference

        decline_reason: None | str
        decline_reason = self.decline_reason

        requested_at: None | str
        if isinstance(self.requested_at, datetime.datetime):
            requested_at = self.requested_at.isoformat()
        else:
            requested_at = self.requested_at

        decided_at: None | str
        if isinstance(self.decided_at, datetime.datetime):
            decided_at = self.decided_at.isoformat()
        else:
            decided_at = self.decided_at

        withdrawn_at: None | str
        if isinstance(self.withdrawn_at, datetime.datetime):
            withdrawn_at = self.withdrawn_at.isoformat()
        else:
            withdrawn_at = self.withdrawn_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "serviceId": service_id,
            "serviceNumber": service_number,
            "status": status,
            "visitDate": visit_date,
            "arriveFrom": arrive_from,
            "arriveTo": arrive_to,
            "timeZone": time_zone,
            "reason": reason,
            "visitors": visitors,
            "ticketReference": ticket_reference,
            "declineReason": decline_reason,
            "requestedAt": requested_at,
            "decidedAt": decided_at,
            "withdrawnAt": withdrawn_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.colocation_visit_visitors_item import ColocationVisitVisitorsItem # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        service_id = UUID(d.pop("serviceId"))




        service_number = d.pop("serviceNumber")

        status = check_colocation_visit_status(d.pop("status"))




        visit_date = datetime.date.fromisoformat(d.pop("visitDate"))




        arrive_from = d.pop("arriveFrom")

        arrive_to = d.pop("arriveTo")

        time_zone = d.pop("timeZone")

        reason = d.pop("reason")

        visitors = []
        _visitors = d.pop("visitors")
        for visitors_item_data in (_visitors):
            visitors_item = ColocationVisitVisitorsItem.from_dict(visitors_item_data)



            visitors.append(visitors_item)


        def _parse_ticket_reference(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ticket_reference = _parse_ticket_reference(d.pop("ticketReference"))


        def _parse_decline_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        decline_reason = _parse_decline_reason(d.pop("declineReason"))


        def _parse_requested_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                requested_at_type_0 = datetime.datetime.fromisoformat(data)



                return requested_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        requested_at = _parse_requested_at(d.pop("requestedAt"))


        def _parse_decided_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decided_at_type_0 = datetime.datetime.fromisoformat(data)



                return decided_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        decided_at = _parse_decided_at(d.pop("decidedAt"))


        def _parse_withdrawn_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                withdrawn_at_type_0 = datetime.datetime.fromisoformat(data)



                return withdrawn_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        withdrawn_at = _parse_withdrawn_at(d.pop("withdrawnAt"))


        colocation_visit = cls(
            id=id,
            service_id=service_id,
            service_number=service_number,
            status=status,
            visit_date=visit_date,
            arrive_from=arrive_from,
            arrive_to=arrive_to,
            time_zone=time_zone,
            reason=reason,
            visitors=visitors,
            ticket_reference=ticket_reference,
            decline_reason=decline_reason,
            requested_at=requested_at,
            decided_at=decided_at,
            withdrawn_at=withdrawn_at,
        )


        colocation_visit.additional_properties = d
        return colocation_visit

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
