from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_circumstance_change_kind import check_end_user_circumstance_change_kind
from ..models.end_user_circumstance_change_kind import EndUserCircumstanceChangeKind
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="EndUserCircumstanceChange")



@_attrs_define
class EndUserCircumstanceChange:
    """ A change in an end user's circumstances you were told of. A record only.

        Attributes:
            id (UUID): The record's public id.
            kind (EndUserCircumstanceChangeKind):
            told_on (datetime.date): The date you were told.
            told_by (None | str | Unset): Who told you.
            note (None | str | Unset):
            has_document (bool | Unset): Whether a document is kept with it. It is added and opened in the portal.
            recorded_at (datetime.datetime | None | Unset):
            withdrawn_at (datetime.datetime | None | Unset): When it was withdrawn in the portal as recorded in error. Null
                while it stands.
     """

    id: UUID
    kind: EndUserCircumstanceChangeKind
    told_on: datetime.date
    told_by: None | str | Unset = UNSET
    note: None | str | Unset = UNSET
    has_document: bool | Unset = UNSET
    recorded_at: datetime.datetime | None | Unset = UNSET
    withdrawn_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind: str = self.kind

        told_on = self.told_on.isoformat()

        told_by: None | str | Unset
        if isinstance(self.told_by, Unset):
            told_by = UNSET
        else:
            told_by = self.told_by

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        has_document = self.has_document

        recorded_at: None | str | Unset
        if isinstance(self.recorded_at, Unset):
            recorded_at = UNSET
        elif isinstance(self.recorded_at, datetime.datetime):
            recorded_at = self.recorded_at.isoformat()
        else:
            recorded_at = self.recorded_at

        withdrawn_at: None | str | Unset
        if isinstance(self.withdrawn_at, Unset):
            withdrawn_at = UNSET
        elif isinstance(self.withdrawn_at, datetime.datetime):
            withdrawn_at = self.withdrawn_at.isoformat()
        else:
            withdrawn_at = self.withdrawn_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "kind": kind,
            "toldOn": told_on,
        })
        if told_by is not UNSET:
            field_dict["toldBy"] = told_by
        if note is not UNSET:
            field_dict["note"] = note
        if has_document is not UNSET:
            field_dict["hasDocument"] = has_document
        if recorded_at is not UNSET:
            field_dict["recordedAt"] = recorded_at
        if withdrawn_at is not UNSET:
            field_dict["withdrawnAt"] = withdrawn_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        kind = check_end_user_circumstance_change_kind(d.pop("kind"))




        told_on = datetime.date.fromisoformat(d.pop("toldOn"))




        def _parse_told_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        told_by = _parse_told_by(d.pop("toldBy", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        has_document = d.pop("hasDocument", UNSET)

        def _parse_recorded_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                recorded_at_type_0 = datetime.datetime.fromisoformat(data)



                return recorded_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        recorded_at = _parse_recorded_at(d.pop("recordedAt", UNSET))


        def _parse_withdrawn_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                withdrawn_at_type_0 = datetime.datetime.fromisoformat(data)



                return withdrawn_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        withdrawn_at = _parse_withdrawn_at(d.pop("withdrawnAt", UNSET))


        end_user_circumstance_change = cls(
            id=id,
            kind=kind,
            told_on=told_on,
            told_by=told_by,
            note=note,
            has_document=has_document,
            recorded_at=recorded_at,
            withdrawn_at=withdrawn_at,
        )


        end_user_circumstance_change.additional_properties = d
        return end_user_circumstance_change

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
