from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.fax_document_direction import check_fax_document_direction
from ..models.fax_document_direction import FaxDocumentDirection
from ..models.fax_document_status import check_fax_document_status
from ..models.fax_document_status import FaxDocumentStatus
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="FaxDocument")



@_attrs_define
class FaxDocument:
    """ One fax sent or received on your numbers, as Fax History in the portal shows it. It holds metadata only, never the
    document or a link to it.

        Attributes:
            id (UUID): The fax's id, as the `fax.*` webhook events carry it in `faxId`.
            direction (FaxDocumentDirection):
            number (None | str): Your number the fax was received on or sent from. Example: 61299999999.
            remote_number (None | str): The other party's number. Null when it was withheld. Example: 61288887777.
            pages (int): Pages received or sent. 0 until a sent fax has gone through.
            status (FaxDocumentStatus): A received fax is `received`, then `emailed` (sent on by email), `delivered` (kept
                for the portal) or `failed`. A sent fax is `pending` (queued), `rendering`, `dialing` and `sending`, then `sent`
                or `failed`. We retry a busy line or no answer, so a fax can go back to `pending` before it fails for good.
            failure_reason (None | str): Why it failed. Null unless `status` is `failed`. Example: The destination fax
                number is busy..
            end_user (None | str): The end user's account number when the fax is theirs. Null when it is yours. Example:
                100245.
            created_at (datetime.datetime | None): When the fax was received, or queued to send.
            completed_at (datetime.datetime | None): When it finished arriving or finished sending. Null until then.
     """

    id: UUID
    direction: FaxDocumentDirection
    number: None | str
    remote_number: None | str
    pages: int
    status: FaxDocumentStatus
    failure_reason: None | str
    end_user: None | str
    created_at: datetime.datetime | None
    completed_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        direction: str = self.direction

        number: None | str
        number = self.number

        remote_number: None | str
        remote_number = self.remote_number

        pages = self.pages

        status: str = self.status

        failure_reason: None | str
        failure_reason = self.failure_reason

        end_user: None | str
        end_user = self.end_user

        created_at: None | str
        if isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        completed_at: None | str
        if isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "direction": direction,
            "number": number,
            "remoteNumber": remote_number,
            "pages": pages,
            "status": status,
            "failureReason": failure_reason,
            "endUser": end_user,
            "createdAt": created_at,
            "completedAt": completed_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        direction = check_fax_document_direction(d.pop("direction"))




        def _parse_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        number = _parse_number(d.pop("number"))


        def _parse_remote_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        remote_number = _parse_remote_number(d.pop("remoteNumber"))


        pages = d.pop("pages")

        status = check_fax_document_status(d.pop("status"))




        def _parse_failure_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        failure_reason = _parse_failure_reason(d.pop("failureReason"))


        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        def _parse_created_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        created_at = _parse_created_at(d.pop("createdAt"))


        def _parse_completed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)



                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        completed_at = _parse_completed_at(d.pop("completedAt"))


        fax_document = cls(
            id=id,
            direction=direction,
            number=number,
            remote_number=remote_number,
            pages=pages,
            status=status,
            failure_reason=failure_reason,
            end_user=end_user,
            created_at=created_at,
            completed_at=completed_at,
        )


        fax_document.additional_properties = d
        return fax_document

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
