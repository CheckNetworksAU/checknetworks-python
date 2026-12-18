from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.ticket_category import check_ticket_category
from ..models.ticket_category import TicketCategory
from ..models.webhook_ticket_event_data_author import check_webhook_ticket_event_data_author
from ..models.webhook_ticket_event_data_author import WebhookTicketEventDataAuthor
from ..models.webhook_ticket_event_data_from import check_webhook_ticket_event_data_from
from ..models.webhook_ticket_event_data_from import WebhookTicketEventDataFrom
from ..models.webhook_ticket_event_data_priority import check_webhook_ticket_event_data_priority
from ..models.webhook_ticket_event_data_priority import WebhookTicketEventDataPriority
from ..models.webhook_ticket_event_data_status import check_webhook_ticket_event_data_status
from ..models.webhook_ticket_event_data_status import WebhookTicketEventDataStatus
from ..models.webhook_ticket_event_data_to import check_webhook_ticket_event_data_to
from ..models.webhook_ticket_event_data_to import WebhookTicketEventDataTo
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.charge_quote import ChargeQuote
  from ..models.metadata import Metadata





T = TypeVar("T", bound="WebhookTicketEventData")



@_attrs_define
class WebhookTicketEventData:
    """ What every ticket event sends, and the event's own fields. Anything that depends on who reads the ticket, such as
    `canResolve` and `actions`, is on the ticket read only.

        Attributes:
            reference (str): The public ticket reference, as `GET /tickets/{ticketRef}` takes it. Example: INC-7K3F9Q.
            subject (str):  Example: Service down at Head Office.
            status (WebhookTicketEventDataStatus): The ticket's status after the event.
            priority (WebhookTicketEventDataPriority):
            category (TicketCategory): The ticket's category. It says what kind of work the ticket is. We use it
                for routing, and you can filter the list by it.

                The same values apply everywhere a category appears, which is the filter,
                create and the ticket body. The values you may send are exactly the values
                you can be returned.

                `security_incident` is its own category. It is not a technical ticket with a
                note.

                `remote_hands` is on-site hands-and-eyes work at a facility.
                `scam_traceback` is a scam-call traceback handed to a wholesale client to
                continue tracing their own end customer. We raise both of these, and they
                appear on your tickets. An integration that filters the list must expect
                them. `scam_report` is yours to raise. Use it for a scam call or SMS, or a
                spoofed number, reported by you or your customer. `feedback` is feedback
                or a complaint about us. The category does not by itself make the ticket a
                complaint: we flag one that is. `site_visit` is a colocation site visit you
                asked for with `POST /colocation/services/{id}/visits`; we approve or
                decline it on the ticket.
            created_at (datetime.datetime):
            last_activity_at (datetime.datetime | None): The ticket's last message or change.
            external_ref (None | str): Your own reference for this object, such as your customer or job id. It saves you
                keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on your
                account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a trunk
                and a VPN user. Trunks, residential lines and Teams Direct Routing services count as one kind, so a trunk and a
                line cannot share one either. A port in takes one too, kept for the port. The list's `externalRef` filter
                matches it exactly. Set it on create or with PATCH, on create only for a port in, or on an SMS sender request
                when you ask for the sender. Send null to clear it. Null when none is set. Example: CUST-1042.
            metadata (Metadata): Your own key-value pairs on this object. You can set at most 20 keys. Each key can be up to
                40 letters, digits, `_`, `.` or `-`. Each value is text of up to 255 characters. We store them and send them
                back on reads and webhooks. We never act on them. A map you send replaces the one we hold. Send `{}` or null to
                clear it. An empty object when none is set. Example: {'costCentre': 'BNE-04', 'salesRep': 'jlee'}.
            message_id (UUID | Unset): The new message's `id`, as `GET /tickets/{ticketRef}` lists it. On `ticket.replied`
                only.
            author (WebhookTicketEventDataAuthor | Unset): Who wrote the reply. On `ticket.replied` only.
            from_ (WebhookTicketEventDataFrom | Unset): The previous status. On `ticket.statusChanged` and
                `ticket.informationRequired` only.
            to (WebhookTicketEventDataTo | Unset): The new status. On `ticket.statusChanged` only.
            rating (int | Unset): On `ticket.csatSubmitted` only.
            quote (ChargeQuote | Unset): A price our staff quoted on a ticket for colocation remote hands or an extra.
                Accept it and we go ahead; we bill no more than the amount you accepted. A remote-hands request sent with
                `acceptCharge: true` carries one already accepted, at your listed rate.
            reason (str | Unset): Why you passed your end user's ticket to us. On `ticket.passedToPlatform` only.
     """

    reference: str
    subject: str
    status: WebhookTicketEventDataStatus
    priority: WebhookTicketEventDataPriority
    category: TicketCategory
    created_at: datetime.datetime
    last_activity_at: datetime.datetime | None
    external_ref: None | str
    metadata: Metadata
    message_id: UUID | Unset = UNSET
    author: WebhookTicketEventDataAuthor | Unset = UNSET
    from_: WebhookTicketEventDataFrom | Unset = UNSET
    to: WebhookTicketEventDataTo | Unset = UNSET
    rating: int | Unset = UNSET
    quote: ChargeQuote | Unset = UNSET
    reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.charge_quote import ChargeQuote # noqa: PLC0415
        from ..models.metadata import Metadata # noqa: PLC0415
        reference = self.reference

        subject = self.subject

        status: str = self.status

        priority: str = self.priority

        category: str = self.category

        created_at = self.created_at.isoformat()

        last_activity_at: None | str
        if isinstance(self.last_activity_at, datetime.datetime):
            last_activity_at = self.last_activity_at.isoformat()
        else:
            last_activity_at = self.last_activity_at

        external_ref: None | str
        external_ref = self.external_ref

        metadata = self.metadata.to_dict()

        message_id: str | Unset = UNSET
        if not isinstance(self.message_id, Unset):
            message_id = str(self.message_id)

        author: str | Unset = UNSET
        if not isinstance(self.author, Unset):
            author = self.author


        from_: str | Unset = UNSET
        if not isinstance(self.from_, Unset):
            from_ = self.from_


        to: str | Unset = UNSET
        if not isinstance(self.to, Unset):
            to = self.to


        rating = self.rating

        quote: dict[str, Any] | Unset = UNSET
        if not isinstance(self.quote, Unset):
            quote = self.quote.to_dict()

        reason = self.reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "reference": reference,
            "subject": subject,
            "status": status,
            "priority": priority,
            "category": category,
            "createdAt": created_at,
            "lastActivityAt": last_activity_at,
            "externalRef": external_ref,
            "metadata": metadata,
        })
        if message_id is not UNSET:
            field_dict["messageId"] = message_id
        if author is not UNSET:
            field_dict["author"] = author
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if rating is not UNSET:
            field_dict["rating"] = rating
        if quote is not UNSET:
            field_dict["quote"] = quote
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.charge_quote import ChargeQuote # noqa: PLC0415
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        reference = d.pop("reference")

        subject = d.pop("subject")

        status = check_webhook_ticket_event_data_status(d.pop("status"))




        priority = check_webhook_ticket_event_data_priority(d.pop("priority"))




        category = check_ticket_category(d.pop("category"))




        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        def _parse_last_activity_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_activity_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_activity_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_activity_at = _parse_last_activity_at(d.pop("lastActivityAt"))


        def _parse_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_ref = _parse_external_ref(d.pop("externalRef"))


        metadata = Metadata.from_dict(d.pop("metadata"))




        _message_id = d.pop("messageId", UNSET)
        message_id: UUID | Unset
        if isinstance(_message_id,  Unset):
            message_id = UNSET
        else:
            message_id = UUID(_message_id)




        _author = d.pop("author", UNSET)
        author: WebhookTicketEventDataAuthor | Unset
        if isinstance(_author,  Unset):
            author = UNSET
        else:
            author = check_webhook_ticket_event_data_author(_author)




        _from_ = d.pop("from", UNSET)
        from_: WebhookTicketEventDataFrom | Unset
        if isinstance(_from_,  Unset):
            from_ = UNSET
        else:
            from_ = check_webhook_ticket_event_data_from(_from_)




        _to = d.pop("to", UNSET)
        to: WebhookTicketEventDataTo | Unset
        if isinstance(_to,  Unset):
            to = UNSET
        else:
            to = check_webhook_ticket_event_data_to(_to)




        rating = d.pop("rating", UNSET)

        _quote = d.pop("quote", UNSET)
        quote: ChargeQuote | Unset
        if isinstance(_quote,  Unset):
            quote = UNSET
        else:
            quote = ChargeQuote.from_dict(_quote)




        reason = d.pop("reason", UNSET)

        webhook_ticket_event_data = cls(
            reference=reference,
            subject=subject,
            status=status,
            priority=priority,
            category=category,
            created_at=created_at,
            last_activity_at=last_activity_at,
            external_ref=external_ref,
            metadata=metadata,
            message_id=message_id,
            author=author,
            from_=from_,
            to=to,
            rating=rating,
            quote=quote,
            reason=reason,
        )


        webhook_ticket_event_data.additional_properties = d
        return webhook_ticket_event_data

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
