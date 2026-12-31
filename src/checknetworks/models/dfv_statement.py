from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.dfv_statement_missing_commitments_item import check_dfv_statement_missing_commitments_item
from ..models.dfv_statement_missing_commitments_item import DfvStatementMissingCommitmentsItem
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.dfv_statement_approval_type_0 import DfvStatementApprovalType0
  from ..models.dfv_statement_commitments_item import DfvStatementCommitmentsItem
  from ..models.dfv_statement_live_type_0 import DfvStatementLiveType0
  from ..models.dfv_support_channel import DfvSupportChannel
  from ..models.end_user_portal_access import EndUserPortalAccess





T = TypeVar("T", bound="DfvStatement")



@_attrs_define
class DfvStatement:
    """ Your own domestic and family violence statement, under F2025L00664
    (ss16-18). Your end-user portal shows yours once it is published, and is
    not open to your end users until it and your complaints process are both
    published (`endUserAccess`). Approval by your most senior executive,
    confirming the three `commitments` and publishing all happen in the
    portal, at `portalUrl`.

    The wording, `channels` and `approval` are your latest text. Once the
    statement is published, a change waits until it is approved and published
    (`changesPending`), and `live` is what your end users see until then.

        Attributes:
            safety_commitment (None | str): s17(2)(a), your safety policies and procedures.
            continuity_commitment (None | str): s17(2)(b), staying connected and reversing restrictions.
            non_payment_commitment (None | str): s17(2)(c), non-payment and financial hardship assistance.
            contact_instructions (None | str): s17(2)(d), how to contact you for assistance.
            support_organisations (None | str): Your own wording, shown beside the six statutory support services.
            accessibility_note (None | str):
            interim_notice (None | str): A holding notice, kept with the statement. Your end users do not see
                it: until the statement is published, your family violence page shows
                the statutory support services. Changing it keeps approval.
            support_available_from (datetime.date | None):
            channels (list[DfvSupportChannel]):
            approval (DfvStatementApprovalType0 | None): The approval of this text. Null until approved, and again after a
                change to the wording or the channels.
            published_at (datetime.datetime | None): When the version your end users see went live. Null while none is.
            changes_pending (bool): Changes are waiting to be approved and published. The version before
                them stays as it was.
            live (DfvStatementLiveType0 | None): What your end users see now. Null while nothing is published.
            commitments (list[DfvStatementCommitmentsItem]): The three commitments the statement must state (s17(2)(b)),
                each with
                our fixed text and whether you have confirmed it. Confirm them in the
                portal. One you confirm shows on a published statement at once, needs
                no new approval and never waits in `changesPending`.
            missing_commitments (list[DfvStatementMissingCommitmentsItem]): The `key` of each commitment not confirmed.
                While any is here the
                statement can't be published. One that is already published stays up.
            ready_to_publish (bool): Approved, with nothing outstanding.
            outstanding (list[str]): What stands between the statement and publishing.
            portal_url (str): The portal page where the statement is confirmed, approved and published.
            end_user_access (EndUserPortalAccess): Whether your end-user portal is open to your end users. It opens once you
                have published both your complaints process and your DFV statement, and
                filled in your support phone and hours in Portal Branding. Until then your
                end users cannot sign in, and every page of the portal shows that it is not
                available yet, with your name and support details. A portal that has opened
                once stays open without a support phone or hours. `missingContacts` says
                which to fill in.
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
    changes_pending: bool
    live: DfvStatementLiveType0 | None
    commitments: list[DfvStatementCommitmentsItem]
    missing_commitments: list[DfvStatementMissingCommitmentsItem]
    ready_to_publish: bool
    outstanding: list[str]
    portal_url: str
    end_user_access: EndUserPortalAccess
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.dfv_statement_approval_type_0 import DfvStatementApprovalType0 # noqa: PLC0415
        from ..models.dfv_statement_commitments_item import DfvStatementCommitmentsItem # noqa: PLC0415
        from ..models.dfv_statement_live_type_0 import DfvStatementLiveType0 # noqa: PLC0415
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

        changes_pending = self.changes_pending

        live: dict[str, Any] | None
        if isinstance(self.live, DfvStatementLiveType0):
            live = self.live.to_dict()
        else:
            live = self.live

        commitments = []
        for commitments_item_data in self.commitments:
            commitments_item = commitments_item_data.to_dict()
            commitments.append(commitments_item)



        missing_commitments = []
        for missing_commitments_item_data in self.missing_commitments:
            missing_commitments_item: str = missing_commitments_item_data
            missing_commitments.append(missing_commitments_item)



        ready_to_publish = self.ready_to_publish

        outstanding = self.outstanding



        portal_url = self.portal_url

        end_user_access = self.end_user_access.to_dict()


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
            "changesPending": changes_pending,
            "live": live,
            "commitments": commitments,
            "missingCommitments": missing_commitments,
            "readyToPublish": ready_to_publish,
            "outstanding": outstanding,
            "portalUrl": portal_url,
            "endUserAccess": end_user_access,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dfv_statement_approval_type_0 import DfvStatementApprovalType0 # noqa: PLC0415
        from ..models.dfv_statement_commitments_item import DfvStatementCommitmentsItem # noqa: PLC0415
        from ..models.dfv_statement_live_type_0 import DfvStatementLiveType0 # noqa: PLC0415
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


        changes_pending = d.pop("changesPending")

        def _parse_live(data: object) -> DfvStatementLiveType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                live_type_0 = DfvStatementLiveType0.from_dict(data)



                return live_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DfvStatementLiveType0 | None, data)

        live = _parse_live(d.pop("live"))


        commitments = []
        _commitments = d.pop("commitments")
        for commitments_item_data in (_commitments):
            commitments_item = DfvStatementCommitmentsItem.from_dict(commitments_item_data)



            commitments.append(commitments_item)


        missing_commitments = []
        _missing_commitments = d.pop("missingCommitments")
        for missing_commitments_item_data in (_missing_commitments):
            missing_commitments_item = check_dfv_statement_missing_commitments_item(missing_commitments_item_data)



            missing_commitments.append(missing_commitments_item)


        ready_to_publish = d.pop("readyToPublish")

        outstanding = cast(list[str], d.pop("outstanding"))


        portal_url = d.pop("portalUrl")

        end_user_access = EndUserPortalAccess.from_dict(d.pop("endUserAccess"))




        dfv_statement = cls(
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
            changes_pending=changes_pending,
            live=live,
            commitments=commitments,
            missing_commitments=missing_commitments,
            ready_to_publish=ready_to_publish,
            outstanding=outstanding,
            portal_url=portal_url,
            end_user_access=end_user_access,
        )


        dfv_statement.additional_properties = d
        return dfv_statement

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
