from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_representative_authorities_item import check_end_user_representative_authorities_item
from ..models.end_user_representative_authorities_item import EndUserRepresentativeAuthoritiesItem
from ..models.end_user_representative_kind import check_end_user_representative_kind
from ..models.end_user_representative_kind import EndUserRepresentativeKind
from ..models.end_user_representative_status import check_end_user_representative_status
from ..models.end_user_representative_status import EndUserRepresentativeStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="EndUserRepresentative")



@_attrs_define
class EndUserRepresentative:
    """ Someone the end user has authorised to act for them (IGN017). Only an active one confers authority.

        Attributes:
            id (UUID): The representative's public id.
            name (str):
            kind (EndUserRepresentativeKind):
            authorities (list[EndUserRepresentativeAuthoritiesItem]): The areas they may act on. `full` covers every area.
                When it is present, it is the only one listed.
            status (EndUserRepresentativeStatus):
            email (None | str | Unset):
            phone (None | str | Unset):
            notes (None | str | Unset):
            appointed_at (datetime.datetime | None | Unset):
            revoked_at (datetime.datetime | None | Unset):
            revocation_reason (None | str | Unset):
     """

    id: UUID
    name: str
    kind: EndUserRepresentativeKind
    authorities: list[EndUserRepresentativeAuthoritiesItem]
    status: EndUserRepresentativeStatus
    email: None | str | Unset = UNSET
    phone: None | str | Unset = UNSET
    notes: None | str | Unset = UNSET
    appointed_at: datetime.datetime | None | Unset = UNSET
    revoked_at: datetime.datetime | None | Unset = UNSET
    revocation_reason: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        kind: str = self.kind

        authorities = []
        for authorities_item_data in self.authorities:
            authorities_item: str = authorities_item_data
            authorities.append(authorities_item)



        status: str = self.status

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        phone: None | str | Unset
        if isinstance(self.phone, Unset):
            phone = UNSET
        else:
            phone = self.phone

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        appointed_at: None | str | Unset
        if isinstance(self.appointed_at, Unset):
            appointed_at = UNSET
        elif isinstance(self.appointed_at, datetime.datetime):
            appointed_at = self.appointed_at.isoformat()
        else:
            appointed_at = self.appointed_at

        revoked_at: None | str | Unset
        if isinstance(self.revoked_at, Unset):
            revoked_at = UNSET
        elif isinstance(self.revoked_at, datetime.datetime):
            revoked_at = self.revoked_at.isoformat()
        else:
            revoked_at = self.revoked_at

        revocation_reason: None | str | Unset
        if isinstance(self.revocation_reason, Unset):
            revocation_reason = UNSET
        else:
            revocation_reason = self.revocation_reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
            "kind": kind,
            "authorities": authorities,
            "status": status,
        })
        if email is not UNSET:
            field_dict["email"] = email
        if phone is not UNSET:
            field_dict["phone"] = phone
        if notes is not UNSET:
            field_dict["notes"] = notes
        if appointed_at is not UNSET:
            field_dict["appointedAt"] = appointed_at
        if revoked_at is not UNSET:
            field_dict["revokedAt"] = revoked_at
        if revocation_reason is not UNSET:
            field_dict["revocationReason"] = revocation_reason

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        name = d.pop("name")

        kind = check_end_user_representative_kind(d.pop("kind"))




        authorities = []
        _authorities = d.pop("authorities")
        for authorities_item_data in (_authorities):
            authorities_item = check_end_user_representative_authorities_item(authorities_item_data)



            authorities.append(authorities_item)


        status = check_end_user_representative_status(d.pop("status"))




        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))


        def _parse_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone = _parse_phone(d.pop("phone", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_appointed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                appointed_at_type_0 = datetime.datetime.fromisoformat(data)



                return appointed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        appointed_at = _parse_appointed_at(d.pop("appointedAt", UNSET))


        def _parse_revoked_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                revoked_at_type_0 = datetime.datetime.fromisoformat(data)



                return revoked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        revoked_at = _parse_revoked_at(d.pop("revokedAt", UNSET))


        def _parse_revocation_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        revocation_reason = _parse_revocation_reason(d.pop("revocationReason", UNSET))


        end_user_representative = cls(
            id=id,
            name=name,
            kind=kind,
            authorities=authorities,
            status=status,
            email=email,
            phone=phone,
            notes=notes,
            appointed_at=appointed_at,
            revoked_at=revoked_at,
            revocation_reason=revocation_reason,
        )


        end_user_representative.additional_properties = d
        return end_user_representative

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
