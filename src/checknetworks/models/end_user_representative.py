from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_representative_authorities_item import check_end_user_representative_authorities_item
from ..models.end_user_representative_authorities_item import EndUserRepresentativeAuthoritiesItem
from ..models.end_user_representative_authority_form_type_1 import check_end_user_representative_authority_form_type_1
from ..models.end_user_representative_authority_form_type_1 import EndUserRepresentativeAuthorityFormType1
from ..models.end_user_representative_authority_form_type_2_type_1 import check_end_user_representative_authority_form_type_2_type_1
from ..models.end_user_representative_authority_form_type_2_type_1 import EndUserRepresentativeAuthorityFormType2Type1
from ..models.end_user_representative_authority_form_type_3_type_1 import check_end_user_representative_authority_form_type_3_type_1
from ..models.end_user_representative_authority_form_type_3_type_1 import EndUserRepresentativeAuthorityFormType3Type1
from ..models.end_user_representative_end_user_notice_type_1 import check_end_user_representative_end_user_notice_type_1
from ..models.end_user_representative_end_user_notice_type_1 import EndUserRepresentativeEndUserNoticeType1
from ..models.end_user_representative_end_user_notice_type_2_type_1 import check_end_user_representative_end_user_notice_type_2_type_1
from ..models.end_user_representative_end_user_notice_type_2_type_1 import EndUserRepresentativeEndUserNoticeType2Type1
from ..models.end_user_representative_end_user_notice_type_3_type_1 import check_end_user_representative_end_user_notice_type_3_type_1
from ..models.end_user_representative_end_user_notice_type_3_type_1 import EndUserRepresentativeEndUserNoticeType3Type1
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
            contacts_masked (bool): Whether `email` and `phone` are withheld, as the end user's own contacts are.
            kind (EndUserRepresentativeKind):
            authorities (list[EndUserRepresentativeAuthoritiesItem]): The areas they may act on. `full` covers every area.
                When it is present, it is the only one listed. An advocate has none, except one recorded before advocates
                stopped holding any.
            status (EndUserRepresentativeStatus):
            email (None | str | Unset): Null while `contactsMasked` is true.
            phone (None | str | Unset): Null while `contactsMasked` is true.
            notes (None | str | Unset):
            authority_form (EndUserRepresentativeAuthorityFormType1 | EndUserRepresentativeAuthorityFormType2Type1 |
                EndUserRepresentativeAuthorityFormType3Type1 | None | Unset): The form of authority they were accepted on.
            evidence_note (None | str | Unset): What was sighted, when no document is held or as well as one.
            circumstances (None | str | Unset): How and why they were appointed.
            appointed_on (datetime.date | None | Unset): The day the end user appointed them. `appointedAt` is when it was
                recorded.
            ends_on (datetime.date | None | Unset): The last day their authority holds. Null means no end. After it they can
                no longer act and their portal login stops working, but they stay `active` until you revoke them. A later date,
                or null, lets their login work again.
            has_evidence_document (bool | Unset): Whether the authority document is held. It is added and opened in the
                portal.
            end_user_notice (EndUserRepresentativeEndUserNoticeType1 | EndUserRepresentativeEndUserNoticeType2Type1 |
                EndUserRepresentativeEndUserNoticeType3Type1 | None | Unset): What came of our last email telling the end user
                what this person can
                do. `sent` means we emailed it. On `held` (their safety record does not
                allow email), `no_address` and `failed`, tell them yourself.
            appointed_at (datetime.datetime | None | Unset): When the appointment was recorded.
            revoked_at (datetime.datetime | None | Unset):
            revocation_reason (None | str | Unset):
            portal_login_left (bool | Unset): True on a revoked representative who still has a portal login or an
                open invite we could not tell came from their appointment. Check it,
                and remove it if they shouldn't have it.
     """

    id: UUID
    name: str
    contacts_masked: bool
    kind: EndUserRepresentativeKind
    authorities: list[EndUserRepresentativeAuthoritiesItem]
    status: EndUserRepresentativeStatus
    email: None | str | Unset = UNSET
    phone: None | str | Unset = UNSET
    notes: None | str | Unset = UNSET
    authority_form: EndUserRepresentativeAuthorityFormType1 | EndUserRepresentativeAuthorityFormType2Type1 | EndUserRepresentativeAuthorityFormType3Type1 | None | Unset = UNSET
    evidence_note: None | str | Unset = UNSET
    circumstances: None | str | Unset = UNSET
    appointed_on: datetime.date | None | Unset = UNSET
    ends_on: datetime.date | None | Unset = UNSET
    has_evidence_document: bool | Unset = UNSET
    end_user_notice: EndUserRepresentativeEndUserNoticeType1 | EndUserRepresentativeEndUserNoticeType2Type1 | EndUserRepresentativeEndUserNoticeType3Type1 | None | Unset = UNSET
    appointed_at: datetime.datetime | None | Unset = UNSET
    revoked_at: datetime.datetime | None | Unset = UNSET
    revocation_reason: None | str | Unset = UNSET
    portal_login_left: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        contacts_masked = self.contacts_masked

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

        has_evidence_document = self.has_evidence_document

        end_user_notice: None | str | Unset
        if isinstance(self.end_user_notice, Unset):
            end_user_notice = UNSET
        elif isinstance(self.end_user_notice, str):
            end_user_notice = self.end_user_notice
        elif isinstance(self.end_user_notice, str):
            end_user_notice = self.end_user_notice
        elif isinstance(self.end_user_notice, str):
            end_user_notice = self.end_user_notice
        else:
            end_user_notice = self.end_user_notice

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

        portal_login_left = self.portal_login_left


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
            "contactsMasked": contacts_masked,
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
        if has_evidence_document is not UNSET:
            field_dict["hasEvidenceDocument"] = has_evidence_document
        if end_user_notice is not UNSET:
            field_dict["endUserNotice"] = end_user_notice
        if appointed_at is not UNSET:
            field_dict["appointedAt"] = appointed_at
        if revoked_at is not UNSET:
            field_dict["revokedAt"] = revoked_at
        if revocation_reason is not UNSET:
            field_dict["revocationReason"] = revocation_reason
        if portal_login_left is not UNSET:
            field_dict["portalLoginLeft"] = portal_login_left

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        name = d.pop("name")

        contacts_masked = d.pop("contactsMasked")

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


        def _parse_authority_form(data: object) -> EndUserRepresentativeAuthorityFormType1 | EndUserRepresentativeAuthorityFormType2Type1 | EndUserRepresentativeAuthorityFormType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                authority_form_type_1 = check_end_user_representative_authority_form_type_1(data)



                return authority_form_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                authority_form_type_2_type_1 = check_end_user_representative_authority_form_type_2_type_1(data)



                return authority_form_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                authority_form_type_3_type_1 = check_end_user_representative_authority_form_type_3_type_1(data)



                return authority_form_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserRepresentativeAuthorityFormType1 | EndUserRepresentativeAuthorityFormType2Type1 | EndUserRepresentativeAuthorityFormType3Type1 | None | Unset, data)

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


        has_evidence_document = d.pop("hasEvidenceDocument", UNSET)

        def _parse_end_user_notice(data: object) -> EndUserRepresentativeEndUserNoticeType1 | EndUserRepresentativeEndUserNoticeType2Type1 | EndUserRepresentativeEndUserNoticeType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_user_notice_type_1 = check_end_user_representative_end_user_notice_type_1(data)



                return end_user_notice_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_user_notice_type_2_type_1 = check_end_user_representative_end_user_notice_type_2_type_1(data)



                return end_user_notice_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_user_notice_type_3_type_1 = check_end_user_representative_end_user_notice_type_3_type_1(data)



                return end_user_notice_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserRepresentativeEndUserNoticeType1 | EndUserRepresentativeEndUserNoticeType2Type1 | EndUserRepresentativeEndUserNoticeType3Type1 | None | Unset, data)

        end_user_notice = _parse_end_user_notice(d.pop("endUserNotice", UNSET))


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


        portal_login_left = d.pop("portalLoginLeft", UNSET)

        end_user_representative = cls(
            id=id,
            name=name,
            contacts_masked=contacts_masked,
            kind=kind,
            authorities=authorities,
            status=status,
            email=email,
            phone=phone,
            notes=notes,
            authority_form=authority_form,
            evidence_note=evidence_note,
            circumstances=circumstances,
            appointed_on=appointed_on,
            ends_on=ends_on,
            has_evidence_document=has_evidence_document,
            end_user_notice=end_user_notice,
            appointed_at=appointed_at,
            revoked_at=revoked_at,
            revocation_reason=revocation_reason,
            portal_login_left=portal_login_left,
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
