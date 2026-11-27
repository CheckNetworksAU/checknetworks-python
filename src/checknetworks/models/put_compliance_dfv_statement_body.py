from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="PutComplianceDfvStatementBody")



@_attrs_define
class PutComplianceDfvStatementBody:
    """ 
        Attributes:
            safety_commitment (None | str | Unset):
            continuity_commitment (None | str | Unset):
            non_payment_commitment (None | str | Unset):
            contact_instructions (None | str | Unset):
            support_organisations (None | str | Unset):
            accessibility_note (None | str | Unset):
            interim_notice (None | str | Unset):
            support_available_from (datetime.date | None | Unset):
     """

    safety_commitment: None | str | Unset = UNSET
    continuity_commitment: None | str | Unset = UNSET
    non_payment_commitment: None | str | Unset = UNSET
    contact_instructions: None | str | Unset = UNSET
    support_organisations: None | str | Unset = UNSET
    accessibility_note: None | str | Unset = UNSET
    interim_notice: None | str | Unset = UNSET
    support_available_from: datetime.date | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        safety_commitment: None | str | Unset
        if isinstance(self.safety_commitment, Unset):
            safety_commitment = UNSET
        else:
            safety_commitment = self.safety_commitment

        continuity_commitment: None | str | Unset
        if isinstance(self.continuity_commitment, Unset):
            continuity_commitment = UNSET
        else:
            continuity_commitment = self.continuity_commitment

        non_payment_commitment: None | str | Unset
        if isinstance(self.non_payment_commitment, Unset):
            non_payment_commitment = UNSET
        else:
            non_payment_commitment = self.non_payment_commitment

        contact_instructions: None | str | Unset
        if isinstance(self.contact_instructions, Unset):
            contact_instructions = UNSET
        else:
            contact_instructions = self.contact_instructions

        support_organisations: None | str | Unset
        if isinstance(self.support_organisations, Unset):
            support_organisations = UNSET
        else:
            support_organisations = self.support_organisations

        accessibility_note: None | str | Unset
        if isinstance(self.accessibility_note, Unset):
            accessibility_note = UNSET
        else:
            accessibility_note = self.accessibility_note

        interim_notice: None | str | Unset
        if isinstance(self.interim_notice, Unset):
            interim_notice = UNSET
        else:
            interim_notice = self.interim_notice

        support_available_from: None | str | Unset
        if isinstance(self.support_available_from, Unset):
            support_available_from = UNSET
        elif isinstance(self.support_available_from, datetime.date):
            support_available_from = self.support_available_from.isoformat()
        else:
            support_available_from = self.support_available_from


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if safety_commitment is not UNSET:
            field_dict["safetyCommitment"] = safety_commitment
        if continuity_commitment is not UNSET:
            field_dict["continuityCommitment"] = continuity_commitment
        if non_payment_commitment is not UNSET:
            field_dict["nonPaymentCommitment"] = non_payment_commitment
        if contact_instructions is not UNSET:
            field_dict["contactInstructions"] = contact_instructions
        if support_organisations is not UNSET:
            field_dict["supportOrganisations"] = support_organisations
        if accessibility_note is not UNSET:
            field_dict["accessibilityNote"] = accessibility_note
        if interim_notice is not UNSET:
            field_dict["interimNotice"] = interim_notice
        if support_available_from is not UNSET:
            field_dict["supportAvailableFrom"] = support_available_from

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_safety_commitment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        safety_commitment = _parse_safety_commitment(d.pop("safetyCommitment", UNSET))


        def _parse_continuity_commitment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        continuity_commitment = _parse_continuity_commitment(d.pop("continuityCommitment", UNSET))


        def _parse_non_payment_commitment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        non_payment_commitment = _parse_non_payment_commitment(d.pop("nonPaymentCommitment", UNSET))


        def _parse_contact_instructions(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_instructions = _parse_contact_instructions(d.pop("contactInstructions", UNSET))


        def _parse_support_organisations(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        support_organisations = _parse_support_organisations(d.pop("supportOrganisations", UNSET))


        def _parse_accessibility_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        accessibility_note = _parse_accessibility_note(d.pop("accessibilityNote", UNSET))


        def _parse_interim_notice(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        interim_notice = _parse_interim_notice(d.pop("interimNotice", UNSET))


        def _parse_support_available_from(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                support_available_from_type_0 = datetime.date.fromisoformat(data)



                return support_available_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        support_available_from = _parse_support_available_from(d.pop("supportAvailableFrom", UNSET))


        put_compliance_dfv_statement_body = cls(
            safety_commitment=safety_commitment,
            continuity_commitment=continuity_commitment,
            non_payment_commitment=non_payment_commitment,
            contact_instructions=contact_instructions,
            support_organisations=support_organisations,
            accessibility_note=accessibility_note,
            interim_notice=interim_notice,
            support_available_from=support_available_from,
        )


        put_compliance_dfv_statement_body.additional_properties = d
        return put_compliance_dfv_statement_body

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
