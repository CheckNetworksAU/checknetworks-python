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






T = TypeVar("T", bound="SmsSender")



@_attrs_define
class SmsSender:
    """ A sender your account has asked for or holds: a number you control, or a sender ID (3 to 11 letters and digits).
    Numbers you hold with us are approved automatically; anything else is checked by our team first.

        Attributes:
            id (UUID): The request's public id, for `DELETE /sms/senders/{id}`. Example:
                3e6a9d2f-7b14-4c58-9f03-b2d8e1a6c47f.
            sender (str):  Example: HarbourCafe.
            status (SmsSenderStatus): `pending` until our team decides it; only an `approved` sender can be used with `POST
                /sms`. `revoked` is a sender that left your account; `withdrawn` is a request you took back.
            end_user (None | str): The end user the sender belongs to, by its public number. Null when it is your own.
            requested_at (datetime.datetime | None):
            approved_at (datetime.datetime | None):
            revoked_at (datetime.datetime | None):
     """

    id: UUID
    sender: str
    status: SmsSenderStatus
    end_user: None | str
    requested_at: datetime.datetime | None
    approved_at: datetime.datetime | None
    revoked_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        sender = self.sender

        status: str = self.status

        end_user: None | str
        end_user = self.end_user

        requested_at: None | str
        if isinstance(self.requested_at, datetime.datetime):
            requested_at = self.requested_at.isoformat()
        else:
            requested_at = self.requested_at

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


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "sender": sender,
            "status": status,
            "endUser": end_user,
            "requestedAt": requested_at,
            "approvedAt": approved_at,
            "revokedAt": revoked_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        sender = d.pop("sender")

        status = check_sms_sender_status(d.pop("status"))




        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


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


        sms_sender = cls(
            id=id,
            sender=sender,
            status=status,
            end_user=end_user,
            requested_at=requested_at,
            approved_at=approved_at,
            revoked_at=revoked_at,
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
