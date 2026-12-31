from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.change_end_user_safety_representative_body_authorities_item import ChangeEndUserSafetyRepresentativeBodyAuthoritiesItem
from ..models.change_end_user_safety_representative_body_authorities_item import check_change_end_user_safety_representative_body_authorities_item
from ..models.change_end_user_safety_representative_body_authority_form import ChangeEndUserSafetyRepresentativeBodyAuthorityForm
from ..models.change_end_user_safety_representative_body_authority_form import check_change_end_user_safety_representative_body_authority_form
from ..models.change_end_user_safety_representative_body_kind import ChangeEndUserSafetyRepresentativeBodyKind
from ..models.change_end_user_safety_representative_body_kind import check_change_end_user_safety_representative_body_kind
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="ChangeEndUserSafetyRepresentativeBody")



@_attrs_define
class ChangeEndUserSafetyRepresentativeBody:
    """ 
        Attributes:
            name (str | Unset):
            email (None | str | Unset):
            phone (None | str | Unset):
            kind (ChangeEndUserSafetyRepresentativeBodyKind | Unset):
            authorities (list[ChangeEndUserSafetyRepresentativeBodyAuthoritiesItem] | Unset): At least one for an authorised
                representative or a power of attorney. None for an advocate.
            notes (None | str | Unset):
            authority_form (ChangeEndUserSafetyRepresentativeBodyAuthorityForm | Unset): The form of authority you accepted.
            evidence_note (None | str | Unset): What you sighted.
            circumstances (None | str | Unset): How and why they were appointed.
            appointed_on (datetime.date | None | Unset): The day the end user appointed them, today or earlier.
            ends_on (datetime.date | None | Unset): The last day their authority holds. Null means no end.
     """

    name: str | Unset = UNSET
    email: None | str | Unset = UNSET
    phone: None | str | Unset = UNSET
    kind: ChangeEndUserSafetyRepresentativeBodyKind | Unset = UNSET
    authorities: list[ChangeEndUserSafetyRepresentativeBodyAuthoritiesItem] | Unset = UNSET
    notes: None | str | Unset = UNSET
    authority_form: ChangeEndUserSafetyRepresentativeBodyAuthorityForm | Unset = UNSET
    evidence_note: None | str | Unset = UNSET
    circumstances: None | str | Unset = UNSET
    appointed_on: datetime.date | None | Unset = UNSET
    ends_on: datetime.date | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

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

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind


        authorities: list[str] | Unset = UNSET
        if not isinstance(self.authorities, Unset):
            authorities = []
            for authorities_item_data in self.authorities:
                authorities_item: str = authorities_item_data
                authorities.append(authorities_item)



        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        authority_form: str | Unset = UNSET
        if not isinstance(self.authority_form, Unset):
            authority_form = self.authority_form


        evidence_note: None | str | Unset
        if isinstance(self.evidence_note, Unset):
            evidence_note = UNSET
        else:
            evidence_note = self.evidence_note

        circumstances: None | str | Unset
        if isinstance(self.circumstances, Unset):
            circumstances = UNSET
        else:
            circumstances = self.circumstances

        appointed_on: None | str | Unset
        if isinstance(self.appointed_on, Unset):
            appointed_on = UNSET
        elif isinstance(self.appointed_on, datetime.date):
            appointed_on = self.appointed_on.isoformat()
        else:
            appointed_on = self.appointed_on

        ends_on: None | str | Unset
        if isinstance(self.ends_on, Unset):
            ends_on = UNSET
        elif isinstance(self.ends_on, datetime.date):
            ends_on = self.ends_on.isoformat()
        else:
            ends_on = self.ends_on


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if email is not UNSET:
            field_dict["email"] = email
        if phone is not UNSET:
            field_dict["phone"] = phone
        if kind is not UNSET:
            field_dict["kind"] = kind
        if authorities is not UNSET:
            field_dict["authorities"] = authorities
        if notes is not UNSET:
            field_dict["notes"] = notes
        if authority_form is not UNSET:
            field_dict["authorityForm"] = authority_form
        if evidence_note is not UNSET:
            field_dict["evidenceNote"] = evidence_note
        if circumstances is not UNSET:
            field_dict["circumstances"] = circumstances
        if appointed_on is not UNSET:
            field_dict["appointedOn"] = appointed_on
        if ends_on is not UNSET:
            field_dict["endsOn"] = ends_on

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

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


        _kind = d.pop("kind", UNSET)
        kind: ChangeEndUserSafetyRepresentativeBodyKind | Unset
        if isinstance(_kind,  Unset):
            kind = UNSET
        else:
            kind = check_change_end_user_safety_representative_body_kind(_kind)




        _authorities = d.pop("authorities", UNSET)
        authorities: list[ChangeEndUserSafetyRepresentativeBodyAuthoritiesItem] | Unset = UNSET
        if _authorities is not UNSET:
            authorities = []
            for authorities_item_data in _authorities:
                authorities_item = check_change_end_user_safety_representative_body_authorities_item(authorities_item_data)



                authorities.append(authorities_item)


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        _authority_form = d.pop("authorityForm", UNSET)
        authority_form: ChangeEndUserSafetyRepresentativeBodyAuthorityForm | Unset
        if isinstance(_authority_form,  Unset):
            authority_form = UNSET
        else:
            authority_form = check_change_end_user_safety_representative_body_authority_form(_authority_form)




        def _parse_evidence_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        evidence_note = _parse_evidence_note(d.pop("evidenceNote", UNSET))


        def _parse_circumstances(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        circumstances = _parse_circumstances(d.pop("circumstances", UNSET))


        def _parse_appointed_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                appointed_on_type_0 = datetime.date.fromisoformat(data)



                return appointed_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        appointed_on = _parse_appointed_on(d.pop("appointedOn", UNSET))


        def _parse_ends_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ends_on_type_0 = datetime.date.fromisoformat(data)



                return ends_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        ends_on = _parse_ends_on(d.pop("endsOn", UNSET))


        change_end_user_safety_representative_body = cls(
            name=name,
            email=email,
            phone=phone,
            kind=kind,
            authorities=authorities,
            notes=notes,
            authority_form=authority_form,
            evidence_note=evidence_note,
            circumstances=circumstances,
            appointed_on=appointed_on,
            ends_on=ends_on,
        )


        change_end_user_safety_representative_body.additional_properties = d
        return change_end_user_safety_representative_body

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
