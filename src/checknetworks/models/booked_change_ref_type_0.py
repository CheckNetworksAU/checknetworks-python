from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.booked_change_ref_type_0_kind import BookedChangeRefType0Kind
from ..models.booked_change_ref_type_0_kind import check_booked_change_ref_type_0_kind
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="BookedChangeRefType0")



@_attrs_define
class BookedChangeRefType0:
    """ The change booked on this service or trunk for a later date, or null when there is none. `GET /account/booked-
    changes` lists it in full. `DELETE /account/booked-changes/{id}` cancels it.

        Attributes:
            id (UUID): The booked change's id.
            kind (BookedChangeRefType0Kind):
            effective_on (datetime.date): The day it takes effect.
     """

    id: UUID
    kind: BookedChangeRefType0Kind
    effective_on: datetime.date
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind: str = self.kind

        effective_on = self.effective_on.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "kind": kind,
            "effectiveOn": effective_on,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        kind = check_booked_change_ref_type_0_kind(d.pop("kind"))




        effective_on = datetime.date.fromisoformat(d.pop("effectiveOn"))




        booked_change_ref_type_0 = cls(
            id=id,
            kind=kind,
            effective_on=effective_on,
        )


        booked_change_ref_type_0.additional_properties = d
        return booked_change_ref_type_0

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
