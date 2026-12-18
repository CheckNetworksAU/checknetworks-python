from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="ColocationAuthorisedPerson")



@_attrs_define
class ColocationAuthorisedPerson:
    """ Someone you say may visit a colocation service's rack. We check each visitor's photo ID against this list. Removing
    someone keeps them named on the visits already asked for.

        Attributes:
            id (UUID): The person's id on the list, as a visit's `visitorIds` takes it.
            full_name (str): Their name as it appears on their photo ID. Example: Sam Taylor.
            email (str):  Example: sam@example.com.
            mobile (str):  Example: 0412 345 678.
            added_at (datetime.datetime):
            removed_at (datetime.datetime | None): When they were taken off the list. Null while they are on it.
     """

    id: UUID
    full_name: str
    email: str
    mobile: str
    added_at: datetime.datetime
    removed_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        full_name = self.full_name

        email = self.email

        mobile = self.mobile

        added_at = self.added_at.isoformat()

        removed_at: None | str
        if isinstance(self.removed_at, datetime.datetime):
            removed_at = self.removed_at.isoformat()
        else:
            removed_at = self.removed_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "fullName": full_name,
            "email": email,
            "mobile": mobile,
            "addedAt": added_at,
            "removedAt": removed_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        full_name = d.pop("fullName")

        email = d.pop("email")

        mobile = d.pop("mobile")

        added_at = datetime.datetime.fromisoformat(d.pop("addedAt"))




        def _parse_removed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                removed_at_type_0 = datetime.datetime.fromisoformat(data)



                return removed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        removed_at = _parse_removed_at(d.pop("removedAt"))


        colocation_authorised_person = cls(
            id=id,
            full_name=full_name,
            email=email,
            mobile=mobile,
            added_at=added_at,
            removed_at=removed_at,
        )


        colocation_authorised_person.additional_properties = d
        return colocation_authorised_person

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
