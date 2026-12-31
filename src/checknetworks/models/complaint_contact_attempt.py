from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.complaint_contact_method import check_complaint_contact_method
from ..models.complaint_contact_method import ComplaintContactMethod
from typing import cast
import datetime






T = TypeVar("T", bound="ComplaintContactAttempt")



@_attrs_define
class ComplaintContactAttempt:
    """ One attempt to reach the consumer about their complaint.

        Attributes:
            method (ComplaintContactMethod): How the consumer was contacted, or how they told you. Example: phone.
            attempted_at (datetime.datetime):
            note (None | str):
     """

    method: ComplaintContactMethod
    attempted_at: datetime.datetime
    note: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        method: str = self.method

        attempted_at = self.attempted_at.isoformat()

        note: None | str
        note = self.note


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "method": method,
            "attemptedAt": attempted_at,
            "note": note,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        method = check_complaint_contact_method(d.pop("method"))




        attempted_at = datetime.datetime.fromisoformat(d.pop("attemptedAt"))




        def _parse_note(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        note = _parse_note(d.pop("note"))


        complaint_contact_attempt = cls(
            method=method,
            attempted_at=attempted_at,
            note=note,
        )


        complaint_contact_attempt.additional_properties = d
        return complaint_contact_attempt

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
