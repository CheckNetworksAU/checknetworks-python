from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_end_user_representative_body_authorities_type_0_item import check_create_end_user_representative_body_authorities_type_0_item
from ..models.create_end_user_representative_body_authorities_type_0_item import CreateEndUserRepresentativeBodyAuthoritiesType0Item
from ..models.create_end_user_representative_body_authority_form_type_1 import check_create_end_user_representative_body_authority_form_type_1
from ..models.create_end_user_representative_body_authority_form_type_1 import CreateEndUserRepresentativeBodyAuthorityFormType1
from ..models.create_end_user_representative_body_authority_form_type_2_type_1 import check_create_end_user_representative_body_authority_form_type_2_type_1
from ..models.create_end_user_representative_body_authority_form_type_2_type_1 import CreateEndUserRepresentativeBodyAuthorityFormType2Type1
from ..models.create_end_user_representative_body_authority_form_type_3_type_1 import check_create_end_user_representative_body_authority_form_type_3_type_1
from ..models.create_end_user_representative_body_authority_form_type_3_type_1 import CreateEndUserRepresentativeBodyAuthorityFormType3Type1
from ..models.create_end_user_representative_body_kind import check_create_end_user_representative_body_kind
from ..models.create_end_user_representative_body_kind import CreateEndUserRepresentativeBodyKind
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="CreateEndUserRepresentativeBody")



@_attrs_define
class CreateEndUserRepresentativeBody:
    """ 
        Attributes:
            name (str):
            kind (CreateEndUserRepresentativeBodyKind):
            email (None | str | Unset):
            phone (None | str | Unset):
            authorities (list[CreateEndUserRepresentativeBodyAuthoritiesType0Item] | None | Unset): At least one for an
                authorised representative or a power of attorney. None for an advocate.
            notes (None | str | Unset):
            authority_form (CreateEndUserRepresentativeBodyAuthorityFormType1 |
                CreateEndUserRepresentativeBodyAuthorityFormType2Type1 | CreateEndUserRepresentativeBodyAuthorityFormType3Type1
                | None | Unset): The form of authority you accepted. Required unless they are an advocate.
            evidence_note (None | str | Unset): What you sighted. Required unless they are an advocate.
            circumstances (None | str | Unset): How and why they were appointed. Required unless they are an advocate.
            appointed_on (datetime.date | None | Unset): The day the end user appointed them, today or earlier. Not kept for
                an advocate.
            ends_on (datetime.date | None | Unset): The last day their authority holds. Leave it out for no end. Not kept
                for an advocate.
     """

    name: str
    kind: CreateEndUserRepresentativeBodyKind
    email: None | str | Unset = UNSET
    phone: None | str | Unset = UNSET
    authorities: list[CreateEndUserRepresentativeBodyAuthoritiesType0Item] | None | Unset = UNSET
    notes: None | str | Unset = UNSET
    authority_form: CreateEndUserRepresentativeBodyAuthorityFormType1 | CreateEndUserRepresentativeBodyAuthorityFormType2Type1 | CreateEndUserRepresentativeBodyAuthorityFormType3Type1 | None | Unset = UNSET
    evidence_note: None | str | Unset = UNSET
    circumstances: None | str | Unset = UNSET
    appointed_on: datetime.date | None | Unset = UNSET
    ends_on: datetime.date | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        kind: str = self.kind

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

        authorities: list[str] | None | Unset
        if isinstance(self.authorities, Unset):
            authorities = UNSET
        elif isinstance(self.authorities, list):
            authorities = []
            for authorities_type_0_item_data in self.authorities:
                authorities_type_0_item: str = authorities_type_0_item_data
                authorities.append(authorities_type_0_item)


        else:
            authorities = self.authorities

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        authority_form: None | str | Unset
        if isinstance(self.authority_form, Unset):
            authority_form = UNSET
        elif isinstance(self.authority_form, str):
            authority_form = self.authority_form
        elif isinstance(self.authority_form, str):
            authority_form = self.authority_form
        elif isinstance(self.authority_form, str):
            authority_form = self.authority_form
        else:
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
            "name": name,
            "kind": kind,
        })
        if email is not UNSET:
            field_dict["email"] = email
        if phone is not UNSET:
            field_dict["phone"] = phone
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
        name = d.pop("name")

        kind = check_create_end_user_representative_body_kind(d.pop("kind"))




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


        def _parse_authorities(data: object) -> list[CreateEndUserRepresentativeBodyAuthoritiesType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                authorities_type_0 = []
                _authorities_type_0 = data
                for authorities_type_0_item_data in (_authorities_type_0):
                    authorities_type_0_item = check_create_end_user_representative_body_authorities_type_0_item(authorities_type_0_item_data)



                    authorities_type_0.append(authorities_type_0_item)

                return authorities_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CreateEndUserRepresentativeBodyAuthoritiesType0Item] | None | Unset, data)

        authorities = _parse_authorities(d.pop("authorities", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_authority_form(data: object) -> CreateEndUserRepresentativeBodyAuthorityFormType1 | CreateEndUserRepresentativeBodyAuthorityFormType2Type1 | CreateEndUserRepresentativeBodyAuthorityFormType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                authority_form_type_1 = check_create_end_user_representative_body_authority_form_type_1(data)



                return authority_form_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                authority_form_type_2_type_1 = check_create_end_user_representative_body_authority_form_type_2_type_1(data)



                return authority_form_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                authority_form_type_3_type_1 = check_create_end_user_representative_body_authority_form_type_3_type_1(data)



                return authority_form_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateEndUserRepresentativeBodyAuthorityFormType1 | CreateEndUserRepresentativeBodyAuthorityFormType2Type1 | CreateEndUserRepresentativeBodyAuthorityFormType3Type1 | None | Unset, data)

        authority_form = _parse_authority_form(d.pop("authorityForm", UNSET))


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


        create_end_user_representative_body = cls(
            name=name,
            kind=kind,
            email=email,
            phone=phone,
            authorities=authorities,
            notes=notes,
            authority_form=authority_form,
            evidence_note=evidence_note,
            circumstances=circumstances,
            appointed_on=appointed_on,
            ends_on=ends_on,
        )


        create_end_user_representative_body.additional_properties = d
        return create_end_user_representative_body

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
