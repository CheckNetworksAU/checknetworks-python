from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.dfv_statement_approval_type_0 import DfvStatementApprovalType0
  from ..models.dfv_support_channel import DfvSupportChannel
  from ..models.end_user_portal_access import EndUserPortalAccess





T = TypeVar("T", bound="PutComplianceDfvStatementResponse200Result")



@_attrs_define
class PutComplianceDfvStatementResponse200Result:
    """ 
        Attributes:
            safety_commitment (None | str): s17(2)(a), your safety policies and procedures.
            continuity_commitment (None | str): s17(2)(b), staying connected and reversing restrictions.
            non_payment_commitment (None | str): s17(2)(c), non-payment and financial hardship assistance.
            contact_instructions (None | str): s17(2)(d), how to contact you for assistance.
            support_organisations (None | str): Your own wording, shown beside the six statutory support services.
            accessibility_note (None | str):
            interim_notice (None | str): A holding notice, kept with the statement. Your end users do not see
                it: your portal opens only once the statement is published. Changing
                it keeps approval.
            support_available_from (datetime.date | None):
            channels (list[DfvSupportChannel]):
            approval (DfvStatementApprovalType0 | None): Null until approved, and again after a wording change.
            published_at (datetime.datetime | None):
            ready_to_publish (bool): Approved, with nothing outstanding.
            outstanding (list[str]): What stands between the statement and publishing.
            portal_url (str): The portal page where the statement is approved and published.
            end_user_access (EndUserPortalAccess): Whether your end-user portal is open to your end users. It opens once you
                have published both your complaints process and your DFV statement. Until
                then your end users cannot sign in, and every page of the portal shows
                that it is not available yet, with your name and support details.
            approval_revoked (bool): This change revoked an approval and unpublished the statement.
     """

    safety_commitment: None | str
    continuity_commitment: None | str
    non_payment_commitment: None | str
    contact_instructions: None | str
    support_organisations: None | str
    accessibility_note: None | str
    interim_notice: None | str
    support_available_from: datetime.date | None
    channels: list[DfvSupportChannel]
    approval: DfvStatementApprovalType0 | None
    published_at: datetime.datetime | None
    ready_to_publish: bool
    outstanding: list[str]
    portal_url: str
    end_user_access: EndUserPortalAccess
    approval_revoked: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.dfv_statement_approval_type_0 import DfvStatementApprovalType0 # noqa: PLC0415
        from ..models.dfv_support_channel import DfvSupportChannel # noqa: PLC0415
        from ..models.end_user_portal_access import EndUserPortalAccess # noqa: PLC0415
        safety_commitment: None | str
        safety_commitment = self.safety_commitment

        continuity_commitment: None | str
        continuity_commitment = self.continuity_commitment

        non_payment_commitment: None | str
        non_payment_commitment = self.non_payment_commitment

        contact_instructions: None | str
        contact_instructions = self.contact_instructions

        support_organisations: None | str
        support_organisations = self.support_organisations

        accessibility_note: None | str
        accessibility_note = self.accessibility_note

        interim_notice: None | str
        interim_notice = self.interim_notice

        support_available_from: None | str
        if isinstance(self.support_available_from, datetime.date):
            support_available_from = self.support_available_from.isoformat()
        else:
            support_available_from = self.support_available_from

        channels = []
        for channels_item_data in self.channels:
            channels_item = channels_item_data.to_dict()
            channels.append(channels_item)



        approval: dict[str, Any] | None
        if isinstance(self.approval, DfvStatementApprovalType0):
            approval = self.approval.to_dict()
        else:
            approval = self.approval

        published_at: None | str
        if isinstance(self.published_at, datetime.datetime):
            published_at = self.published_at.isoformat()
        else:
            published_at = self.published_at

        ready_to_publish = self.ready_to_publish

        outstanding = self.outstanding



        portal_url = self.portal_url

        end_user_access = self.end_user_access.to_dict()

        approval_revoked = self.approval_revoked


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "safetyCommitment": safety_commitment,
            "continuityCommitment": continuity_commitment,
            "nonPaymentCommitment": non_payment_commitment,
            "contactInstructions": contact_instructions,
            "supportOrganisations": support_organisations,
            "accessibilityNote": accessibility_note,
            "interimNotice": interim_notice,
            "supportAvailableFrom": support_available_from,
            "channels": channels,
            "approval": approval,
            "publishedAt": published_at,
            "readyToPublish": ready_to_publish,
            "outstanding": outstanding,
            "portalUrl": portal_url,
            "endUserAccess": end_user_access,
            "approvalRevoked": approval_revoked,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dfv_statement_approval_type_0 import DfvStatementApprovalType0 # noqa: PLC0415
        from ..models.dfv_support_channel import DfvSupportChannel # noqa: PLC0415
        from ..models.end_user_portal_access import EndUserPortalAccess # noqa: PLC0415
        d = dict(src_dict)
        def _parse_safety_commitment(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        safety_commitment = _parse_safety_commitment(d.pop("safetyCommitment"))


        def _parse_continuity_commitment(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        continuity_commitment = _parse_continuity_commitment(d.pop("continuityCommitment"))


        def _parse_non_payment_commitment(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        non_payment_commitment = _parse_non_payment_commitment(d.pop("nonPaymentCommitment"))


        def _parse_contact_instructions(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        contact_instructions = _parse_contact_instructions(d.pop("contactInstructions"))


        def _parse_support_organisations(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        support_organisations = _parse_support_organisations(d.pop("supportOrganisations"))


        def _parse_accessibility_note(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        accessibility_note = _parse_accessibility_note(d.pop("accessibilityNote"))


        def _parse_interim_notice(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        interim_notice = _parse_interim_notice(d.pop("interimNotice"))


        def _parse_support_available_from(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                support_available_from_type_0 = datetime.date.fromisoformat(data)



                return support_available_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        support_available_from = _parse_support_available_from(d.pop("supportAvailableFrom"))


        channels = []
        _channels = d.pop("channels")
        for channels_item_data in (_channels):
            channels_item = DfvSupportChannel.from_dict(channels_item_data)



            channels.append(channels_item)


        def _parse_approval(data: object) -> DfvStatementApprovalType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                approval_type_0 = DfvStatementApprovalType0.from_dict(data)



                return approval_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DfvStatementApprovalType0 | None, data)

        approval = _parse_approval(d.pop("approval"))


        def _parse_published_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                published_at_type_0 = datetime.datetime.fromisoformat(data)



                return published_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        published_at = _parse_published_at(d.pop("publishedAt"))


        ready_to_publish = d.pop("readyToPublish")

        outstanding = cast(list[str], d.pop("outstanding"))


        portal_url = d.pop("portalUrl")

        end_user_access = EndUserPortalAccess.from_dict(d.pop("endUserAccess"))




        approval_revoked = d.pop("approvalRevoked")

        put_compliance_dfv_statement_response_200_result = cls(
            safety_commitment=safety_commitment,
            continuity_commitment=continuity_commitment,
            non_payment_commitment=non_payment_commitment,
            contact_instructions=contact_instructions,
            support_organisations=support_organisations,
            accessibility_note=accessibility_note,
            interim_notice=interim_notice,
            support_available_from=support_available_from,
            channels=channels,
            approval=approval,
            published_at=published_at,
            ready_to_publish=ready_to_publish,
            outstanding=outstanding,
            portal_url=portal_url,
            end_user_access=end_user_access,
            approval_revoked=approval_revoked,
        )


        put_compliance_dfv_statement_response_200_result.additional_properties = d
        return put_compliance_dfv_statement_response_200_result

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
