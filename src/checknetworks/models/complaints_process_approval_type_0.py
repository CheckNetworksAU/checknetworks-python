from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="ComplaintsProcessApprovalType0")



@_attrs_define
class ComplaintsProcessApprovalType0:
    """ Null until approved, and again after a summary change.

        Attributes:
            most_senior_executive (bool): Whether the approval says this person is your most senior executive
                responsible for complaints handling (s7(2)). False on an approval
                recorded before we asked: record it again before you next publish.
            name (None | str):
            title (None | str):
            approved_at (datetime.datetime | None):
     """

    most_senior_executive: bool
    name: None | str
    title: None | str
    approved_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        most_senior_executive = self.most_senior_executive

        name: None | str
        name = self.name

        title: None | str
        title = self.title

        approved_at: None | str
        if isinstance(self.approved_at, datetime.datetime):
            approved_at = self.approved_at.isoformat()
        else:
            approved_at = self.approved_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "mostSeniorExecutive": most_senior_executive,
            "name": name,
            "title": title,
            "approvedAt": approved_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        most_senior_executive = d.pop("mostSeniorExecutive")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        def _parse_title(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        title = _parse_title(d.pop("title"))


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


        complaints_process_approval_type_0 = cls(
            most_senior_executive=most_senior_executive,
            name=name,
            title=title,
            approved_at=approved_at,
        )


        complaints_process_approval_type_0.additional_properties = d
        return complaints_process_approval_type_0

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
