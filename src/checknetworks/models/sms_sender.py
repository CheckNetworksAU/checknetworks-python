from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.sms_sender_status import check_sms_sender_status
from ..models.sms_sender_status import SmsSenderStatus
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata





T = TypeVar("T", bound="SmsSender")



@_attrs_define
class SmsSender:
    """ A sender your account has asked for or holds. It is a number you control, or a sender ID of 3 to 11 letters and
    digits. We approve numbers you hold with us automatically. Our team checks anything else first, and for any other
    number you first enter a code we text to it.

        Attributes:
            id (UUID): The request's public id, for `DELETE /sms/senders/{id}`. Example:
                3e6a9d2f-7b14-4c58-9f03-b2d8e1a6c47f.
            sender (str):  Example: HarbourCafe.
            status (SmsSenderStatus): `awaiting_code` until you enter the code we texted to the number, with `POST
                /sms/senders/{id}/verify`; our team does not see the request before that. `pending` until our team decides it.
                Only an `approved` sender can be used with `POST /sms`. `rejected` is a request our team declined, with the
                reason in `declineReason`. `revoked` is a sender that left your account. `withdrawn` is a request you took back.
                `blocked` is a sender our team has stopped on your account.
            end_user (None | str): The end user the sender belongs to, by its public number. Null when it is your own.
            brand (None | UUID): The brand the sender is for, by its public id. Only that brand can send as it. Null when it
                is for all your brands.
            requested_at (datetime.datetime | None):
            code_expires_at (datetime.datetime | None): When the code you can enter now expires. Null when no code is
                active. On an `awaiting_code` request that means the code expired, ran out of tries or could not be sent: send
                another with `POST /sms/senders/{id}/verification-code`.
            number_proved_at (datetime.datetime | None): When the code texted to the number was entered. Null for a sender
                ID, a number you hold with us, and a number not proved yet.
            approved_at (datetime.datetime | None):
            revoked_at (datetime.datetime | None):
            decline_reason (None | str): Why our team declined the request, written for you. `sms.senderDeclined` carries
                the same reason. Null unless `status` is `rejected`.
            reason (None | str): Why the sender cannot be used, written for you: on a `rejected` request the same as
                `declineReason`, on a sender our team `revoked` on a notice from the ACMA "Withdrawn on a notice from the ACMA",
                and on a `blocked` sender the reason our team gave. `sms.senderDeclined`, `sms.senderRevoked` and
                `sms.senderBlocked` carry it. Null otherwise, including a sender revoked because you stopped holding its number.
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
     """

    id: UUID
    sender: str
    status: SmsSenderStatus
    end_user: None | str
    brand: None | UUID
    requested_at: datetime.datetime | None
    code_expires_at: datetime.datetime | None
    number_proved_at: datetime.datetime | None
    approved_at: datetime.datetime | None
    revoked_at: datetime.datetime | None
    decline_reason: None | str
    reason: None | str
    external_ref: None | str
    metadata: Metadata
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        id = str(self.id)

        sender = self.sender

        status: str = self.status

        end_user: None | str
        end_user = self.end_user

        brand: None | str
        if isinstance(self.brand, UUID):
            brand = str(self.brand)
        else:
            brand = self.brand

        requested_at: None | str
        if isinstance(self.requested_at, datetime.datetime):
            requested_at = self.requested_at.isoformat()
        else:
            requested_at = self.requested_at

        code_expires_at: None | str
        if isinstance(self.code_expires_at, datetime.datetime):
            code_expires_at = self.code_expires_at.isoformat()
        else:
            code_expires_at = self.code_expires_at

        number_proved_at: None | str
        if isinstance(self.number_proved_at, datetime.datetime):
            number_proved_at = self.number_proved_at.isoformat()
        else:
            number_proved_at = self.number_proved_at

        approved_at: None | str
        if isinstance(self.approved_at, datetime.datetime):
            approved_at = self.approved_at.isoformat()
        else:
            approved_at = self.approved_at

        revoked_at: None | str
        if isinstance(self.revoked_at, datetime.datetime):
            revoked_at = self.revoked_at.isoformat()
        else:
            revoked_at = self.revoked_at

        decline_reason: None | str
        decline_reason = self.decline_reason

        reason: None | str
        reason = self.reason

        external_ref: None | str
        external_ref = self.external_ref

        metadata = self.metadata.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "sender": sender,
            "status": status,
            "endUser": end_user,
            "brand": brand,
            "requestedAt": requested_at,
            "codeExpiresAt": code_expires_at,
            "numberProvedAt": number_proved_at,
            "approvedAt": approved_at,
            "revokedAt": revoked_at,
            "declineReason": decline_reason,
            "reason": reason,
            "externalRef": external_ref,
            "metadata": metadata,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        sender = d.pop("sender")

        status = check_sms_sender_status(d.pop("status"))




        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        def _parse_brand(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                brand_type_0 = UUID(data)



                return brand_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        brand = _parse_brand(d.pop("brand"))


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


        def _parse_code_expires_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                code_expires_at_type_0 = datetime.datetime.fromisoformat(data)



                return code_expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        code_expires_at = _parse_code_expires_at(d.pop("codeExpiresAt"))


        def _parse_number_proved_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                number_proved_at_type_0 = datetime.datetime.fromisoformat(data)



                return number_proved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        number_proved_at = _parse_number_proved_at(d.pop("numberProvedAt"))


        def _parse_approved_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                approved_at_type_0 = datetime.datetime.fromisoformat(data)



                return approved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        approved_at = _parse_approved_at(d.pop("approvedAt"))


        def _parse_revoked_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                revoked_at_type_0 = datetime.datetime.fromisoformat(data)



                return revoked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        revoked_at = _parse_revoked_at(d.pop("revokedAt"))


        def _parse_decline_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        decline_reason = _parse_decline_reason(d.pop("declineReason"))


        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))


        def _parse_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_ref = _parse_external_ref(d.pop("externalRef"))


        metadata = Metadata.from_dict(d.pop("metadata"))




        sms_sender = cls(
            id=id,
            sender=sender,
            status=status,
            end_user=end_user,
            brand=brand,
            requested_at=requested_at,
            code_expires_at=code_expires_at,
            number_proved_at=number_proved_at,
            approved_at=approved_at,
            revoked_at=revoked_at,
            decline_reason=decline_reason,
            reason=reason,
            external_ref=external_ref,
            metadata=metadata,
        )


        sms_sender.additional_properties = d
        return sms_sender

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
