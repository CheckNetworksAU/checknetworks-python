from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.complaint_contact_method import check_complaint_contact_method
from ..models.complaint_contact_method import ComplaintContactMethod
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="PostTicketComplaintContactAttemptBody")



@_attrs_define
class PostTicketComplaintContactAttemptBody:
    """ 
        Attributes:
            method (ComplaintContactMethod): How the consumer was contacted, or how they told you. Example: phone.
            attempted_at (datetime.datetime): When you tried. Not in the future, nor before the complaint was received.
                Example: 2027-01-11T10:30:00+10:00.
            note (None | str | Unset): For your own record. Your end user doesn't see it.
     """

    method: ComplaintContactMethod
    attempted_at: datetime.datetime
    note: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        method: str = self.method

        attempted_at = self.attempted_at.isoformat()

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "method": method,
            "attemptedAt": attempted_at,
        })
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        method = check_complaint_contact_method(d.pop("method"))




        attempted_at = datetime.datetime.fromisoformat(d.pop("attemptedAt"))




        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        post_ticket_complaint_contact_attempt_body = cls(
            method=method,
            attempted_at=attempted_at,
            note=note,
        )


        post_ticket_complaint_contact_attempt_body.additional_properties = d
        return post_ticket_complaint_contact_attempt_body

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
