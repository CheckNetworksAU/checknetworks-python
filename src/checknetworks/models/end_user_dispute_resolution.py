from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="EndUserDisputeResolution")



@_attrs_define
class EndUserDisputeResolution:
    """ 
        Attributes:
            in_progress (bool | Unset): True when a decision is queued and has neither landed nor failed.
            requested (None | str | Unset): The last decision asked for.
            requested_at (datetime.datetime | None | Unset):
            error (None | str | Unset): Why the last decision could not be completed. Retry sends it again.
            notes (None | str | Unset):
            resolved_at (datetime.datetime | None | Unset):
            credit_note_id (None | str | Unset): On a credited dispute, the credit note, at `/end-users/credit-notes/{id}`.
     """

    in_progress: bool | Unset = UNSET
    requested: None | str | Unset = UNSET
    requested_at: datetime.datetime | None | Unset = UNSET
    error: None | str | Unset = UNSET
    notes: None | str | Unset = UNSET
    resolved_at: datetime.datetime | None | Unset = UNSET
    credit_note_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        in_progress = self.in_progress

        requested: None | str | Unset
        if isinstance(self.requested, Unset):
            requested = UNSET
        else:
            requested = self.requested

        requested_at: None | str | Unset
        if isinstance(self.requested_at, Unset):
            requested_at = UNSET
        elif isinstance(self.requested_at, datetime.datetime):
            requested_at = self.requested_at.isoformat()
        else:
            requested_at = self.requested_at

        error: None | str | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        resolved_at: None | str | Unset
        if isinstance(self.resolved_at, Unset):
            resolved_at = UNSET
        elif isinstance(self.resolved_at, datetime.datetime):
            resolved_at = self.resolved_at.isoformat()
        else:
            resolved_at = self.resolved_at

        credit_note_id: None | str | Unset
        if isinstance(self.credit_note_id, Unset):
            credit_note_id = UNSET
        else:
            credit_note_id = self.credit_note_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if in_progress is not UNSET:
            field_dict["inProgress"] = in_progress
        if requested is not UNSET:
            field_dict["requested"] = requested
        if requested_at is not UNSET:
            field_dict["requestedAt"] = requested_at
        if error is not UNSET:
            field_dict["error"] = error
        if notes is not UNSET:
            field_dict["notes"] = notes
        if resolved_at is not UNSET:
            field_dict["resolvedAt"] = resolved_at
        if credit_note_id is not UNSET:
            field_dict["creditNoteId"] = credit_note_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        in_progress = d.pop("inProgress", UNSET)

        def _parse_requested(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        requested = _parse_requested(d.pop("requested", UNSET))


        def _parse_requested_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                requested_at_type_0 = datetime.datetime.fromisoformat(data)



                return requested_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        requested_at = _parse_requested_at(d.pop("requestedAt", UNSET))


        def _parse_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error = _parse_error(d.pop("error", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_resolved_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resolved_at_type_0 = datetime.datetime.fromisoformat(data)



                return resolved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        resolved_at = _parse_resolved_at(d.pop("resolvedAt", UNSET))


        def _parse_credit_note_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        credit_note_id = _parse_credit_note_id(d.pop("creditNoteId", UNSET))


        end_user_dispute_resolution = cls(
            in_progress=in_progress,
            requested=requested,
            requested_at=requested_at,
            error=error,
            notes=notes,
            resolved_at=resolved_at,
            credit_note_id=credit_note_id,
        )


        end_user_dispute_resolution.additional_properties = d
        return end_user_dispute_resolution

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
