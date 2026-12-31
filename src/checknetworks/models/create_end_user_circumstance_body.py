from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_end_user_circumstance_body_kind import check_create_end_user_circumstance_body_kind
from ..models.create_end_user_circumstance_body_kind import CreateEndUserCircumstanceBodyKind
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="CreateEndUserCircumstanceBody")



@_attrs_define
class CreateEndUserCircumstanceBody:
    """ 
        Attributes:
            kind (CreateEndUserCircumstanceBodyKind):
            told_on (datetime.date): The date you were told. Not in the future.
            told_by (str): Who told you, and how they know the end user.
            note (None | str | Unset): Required when `kind` is `other`, to say what changed.
     """

    kind: CreateEndUserCircumstanceBodyKind
    told_on: datetime.date
    told_by: str
    note: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        told_on = self.told_on.isoformat()

        told_by = self.told_by

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "kind": kind,
            "toldOn": told_on,
            "toldBy": told_by,
        })
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = check_create_end_user_circumstance_body_kind(d.pop("kind"))




        told_on = datetime.date.fromisoformat(d.pop("toldOn"))




        told_by = d.pop("toldBy")

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        create_end_user_circumstance_body = cls(
            kind=kind,
            told_on=told_on,
            told_by=told_by,
            note=note,
        )


        create_end_user_circumstance_body.additional_properties = d
        return create_end_user_circumstance_body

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
