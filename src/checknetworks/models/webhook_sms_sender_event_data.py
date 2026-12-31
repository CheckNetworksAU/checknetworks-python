from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_sms_sender_event_data_status import check_webhook_sms_sender_event_data_status
from ..models.webhook_sms_sender_event_data_status import WebhookSmsSenderEventDataStatus
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata





T = TypeVar("T", bound="WebhookSmsSenderEventData")



@_attrs_define
class WebhookSmsSenderEventData:
    """ 
        Attributes:
            id (UUID): The request's id, as `POST /sms/senders` returned it and `GET /sms/senders` lists it. Example:
                7b8c9d0e-1f2a-4b3c-8d4e-5f6a7b8c9d0e.
            sender (str): The sender, a number in E.164 format or a sender ID. Example: YourBrand.
            status (WebhookSmsSenderEventDataStatus): As `GET /sms/senders` reports it. `pending` and `awaiting_code` only
                on `sms.senderUnblocked`, for a sender blocked before it was decided.
            end_user (None | str): The end user the request is for, by its public number. Null when it is your own. Example:
                100042.
            external_ref (None | str): Your own reference for this object, such as your customer or job id. It saves you
                keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on your
                account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a trunk
                and a VPN user. Trunks, residential lines, Teams Direct Routing services and Voice API applications count as one
                kind, so a trunk and a line cannot share one either. A port in takes one too, kept for the port. The list's
                `externalRef` filter matches it exactly. Set it on create or with PATCH, on create only for a port in, or on an
                SMS sender request when you ask for the sender. Send null to clear it. Null when none is set. Example:
                CUST-1042.
            metadata (Metadata): Your own key-value pairs on this object. You can set at most 20 keys. Each key can be up to
                40 letters, digits, `_`, `.` or `-`. Each value is text of up to 255 characters. We store them and send them
                back on reads and webhooks. We never act on them. A map you send replaces the one we hold. Send `{}` or null to
                clear it. An empty object when none is set. Example: {'costCentre': 'BNE-04', 'salesRep': 'jlee'}.
            reason (None | str): Why, written for you, as the sender's `reason` in `GET /sms/senders`: on
                `sms.senderDeclined` why our team declined it, on `sms.senderRevoked` "Withdrawn on a notice from the ACMA", and
                on `sms.senderBlocked` why our team blocked it. Null on `sms.senderApproved` and `sms.senderUnblocked`.
            decided_at (datetime.datetime): When the request was decided, or the sender revoked, blocked or unblocked.
     """

    id: UUID
    sender: str
    status: WebhookSmsSenderEventDataStatus
    end_user: None | str
    external_ref: None | str
    metadata: Metadata
    reason: None | str
    decided_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        id = str(self.id)

        sender = self.sender

        status: str = self.status

        end_user: None | str
        end_user = self.end_user

        external_ref: None | str
        external_ref = self.external_ref

        metadata = self.metadata.to_dict()

        reason: None | str
        reason = self.reason

        decided_at = self.decided_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "sender": sender,
            "status": status,
            "endUser": end_user,
            "externalRef": external_ref,
            "metadata": metadata,
            "reason": reason,
            "decidedAt": decided_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        sender = d.pop("sender")

        status = check_webhook_sms_sender_event_data_status(d.pop("status"))




        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        def _parse_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_ref = _parse_external_ref(d.pop("externalRef"))


        metadata = Metadata.from_dict(d.pop("metadata"))




        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))


        decided_at = datetime.datetime.fromisoformat(d.pop("decidedAt"))




        webhook_sms_sender_event_data = cls(
            id=id,
            sender=sender,
            status=status,
            end_user=end_user,
            external_ref=external_ref,
            metadata=metadata,
            reason=reason,
            decided_at=decided_at,
        )


        webhook_sms_sender_event_data.additional_properties = d
        return webhook_sms_sender_event_data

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
