from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_withdrawn_record_kind import check_end_user_withdrawn_record_kind
from ..models.end_user_withdrawn_record_kind import EndUserWithdrawnRecordKind
from ..models.end_user_withdrawn_record_withdrawn_via import check_end_user_withdrawn_record_withdrawn_via
from ..models.end_user_withdrawn_record_withdrawn_via import EndUserWithdrawnRecordWithdrawnVia
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="EndUserWithdrawnRecord")



@_attrs_define
class EndUserWithdrawnRecord:
    """ An agreement or credit record you withdrew because it was saved in error.
    It holds nothing the record held, and the end user never sees it.

        Attributes:
            id (UUID): The `id` the withdrawn record had. Example: 6d2f9b14-8a37-4c51-b0e9-3f7c1a5d8e42.
            kind (EndUserWithdrawnRecordKind): What was withdrawn. `agreement_files` is only the files, from an agreement
                the end user made in their portal.
            withdrawn_at (datetime.datetime):
            withdrawn_via (EndUserWithdrawnRecordWithdrawnVia):
            withdrawn_by (None | str): The login that withdrew it. Null for the API, or once that login is removed.
            reason (str):  Example: Wrong customer's contract attached.
     """

    id: UUID
    kind: EndUserWithdrawnRecordKind
    withdrawn_at: datetime.datetime
    withdrawn_via: EndUserWithdrawnRecordWithdrawnVia
    withdrawn_by: None | str
    reason: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind: str = self.kind

        withdrawn_at = self.withdrawn_at.isoformat()

        withdrawn_via: str = self.withdrawn_via

        withdrawn_by: None | str
        withdrawn_by = self.withdrawn_by

        reason = self.reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "kind": kind,
            "withdrawnAt": withdrawn_at,
            "withdrawnVia": withdrawn_via,
            "withdrawnBy": withdrawn_by,
            "reason": reason,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        kind = check_end_user_withdrawn_record_kind(d.pop("kind"))




        withdrawn_at = datetime.datetime.fromisoformat(d.pop("withdrawnAt"))




        withdrawn_via = check_end_user_withdrawn_record_withdrawn_via(d.pop("withdrawnVia"))




        def _parse_withdrawn_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        withdrawn_by = _parse_withdrawn_by(d.pop("withdrawnBy"))


        reason = d.pop("reason")

        end_user_withdrawn_record = cls(
            id=id,
            kind=kind,
            withdrawn_at=withdrawn_at,
            withdrawn_via=withdrawn_via,
            withdrawn_by=withdrawn_by,
            reason=reason,
        )


        end_user_withdrawn_record.additional_properties = d
        return end_user_withdrawn_record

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
