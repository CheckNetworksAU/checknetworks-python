from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.complaints_process_approval_type_0 import ComplaintsProcessApprovalType0
  from ..models.complaints_process_outage_report_link_type_0 import ComplaintsProcessOutageReportLinkType0
  from ..models.end_user_portal_access import EndUserPortalAccess





T = TypeVar("T", bound="PutComplianceComplaintsProcessResponse200Result")



@_attrs_define
class PutComplianceComplaintsProcessResponse200Result:
    """ 
        Attributes:
            process_summary (None | str): s8(1)(f), how you handle complaints.
            outage_process_summary (None | str): s10B, how you handle complaints about a network outage.
            contact_phone (None | str):
            contact_email (None | str):
            contact_url (None | str):
            contact_postal_address (None | str):
            hours (None | str):
            outage_procedures_url (None | str): The published link to your outage procedures (s10B(1)(n)), the same one
                as `linkUrl` on `/compliance/outage-procedures`. Null when you publish
                them as a PDF or in our template, or not at all.
            outage_updates (None | str): How you send updates during an outage. This and the next three are added
                to your network outage complaint emails and your outage complaints page.
            outage_information (None | str): What is known about an outage, or where to find it.
            outage_remedies (None | str): What else you can do for someone affected.
            outage_bulk_offer (None | str): An offer you are making to everyone affected, and the last day to accept it.
            outage_report_link (ComplaintsProcessOutageReportLinkType0 | None): The link to how to report an outage, for the
                home page of your own
                website (s10B(2)). Null until your end-user portal is open on your own
                domain.
            approval (ComplaintsProcessApprovalType0 | None): Null until approved, and again after a summary change.
            published_at (datetime.datetime | None):
            ready_to_publish (bool): Approved, with nothing outstanding.
            outstanding (list[str]): What stands between the process and publishing. A process published
                before something here was asked for stays published.
            portal_url (str): The portal page where the process is approved and published.
            end_user_access (EndUserPortalAccess): Whether your end-user portal is open to your end users. It opens once you
                have published both your complaints process and your DFV statement, and
                filled in your support phone and hours in Portal Branding. Until then your
                end users cannot sign in, and every page of the portal shows that it is not
                available yet, with your name and support details. A portal that has opened
                once stays open without a support phone or hours. `missingContacts` says
                which to fill in.
            approval_revoked (bool): This change revoked an approval and unpublished the process.
     """

    process_summary: None | str
    outage_process_summary: None | str
    contact_phone: None | str
    contact_email: None | str
    contact_url: None | str
    contact_postal_address: None | str
    hours: None | str
    outage_procedures_url: None | str
    outage_updates: None | str
    outage_information: None | str
    outage_remedies: None | str
    outage_bulk_offer: None | str
    outage_report_link: ComplaintsProcessOutageReportLinkType0 | None
    approval: ComplaintsProcessApprovalType0 | None
    published_at: datetime.datetime | None
    ready_to_publish: bool
    outstanding: list[str]
    portal_url: str
    end_user_access: EndUserPortalAccess
    approval_revoked: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.complaints_process_approval_type_0 import ComplaintsProcessApprovalType0 # noqa: PLC0415
        from ..models.complaints_process_outage_report_link_type_0 import ComplaintsProcessOutageReportLinkType0 # noqa: PLC0415
        from ..models.end_user_portal_access import EndUserPortalAccess # noqa: PLC0415
        process_summary: None | str
        process_summary = self.process_summary

        outage_process_summary: None | str
        outage_process_summary = self.outage_process_summary

        contact_phone: None | str
        contact_phone = self.contact_phone

        contact_email: None | str
        contact_email = self.contact_email

        contact_url: None | str
        contact_url = self.contact_url

        contact_postal_address: None | str
        contact_postal_address = self.contact_postal_address

        hours: None | str
        hours = self.hours

        outage_procedures_url: None | str
        outage_procedures_url = self.outage_procedures_url

        outage_updates: None | str
        outage_updates = self.outage_updates

        outage_information: None | str
        outage_information = self.outage_information

        outage_remedies: None | str
        outage_remedies = self.outage_remedies

        outage_bulk_offer: None | str
        outage_bulk_offer = self.outage_bulk_offer

        outage_report_link: dict[str, Any] | None
        if isinstance(self.outage_report_link, ComplaintsProcessOutageReportLinkType0):
            outage_report_link = self.outage_report_link.to_dict()
        else:
            outage_report_link = self.outage_report_link

        approval: dict[str, Any] | None
        if isinstance(self.approval, ComplaintsProcessApprovalType0):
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
            "processSummary": process_summary,
            "outageProcessSummary": outage_process_summary,
            "contactPhone": contact_phone,
            "contactEmail": contact_email,
            "contactUrl": contact_url,
            "contactPostalAddress": contact_postal_address,
            "hours": hours,
            "outageProceduresUrl": outage_procedures_url,
            "outageUpdates": outage_updates,
            "outageInformation": outage_information,
            "outageRemedies": outage_remedies,
            "outageBulkOffer": outage_bulk_offer,
            "outageReportLink": outage_report_link,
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
        from ..models.complaints_process_approval_type_0 import ComplaintsProcessApprovalType0 # noqa: PLC0415
        from ..models.complaints_process_outage_report_link_type_0 import ComplaintsProcessOutageReportLinkType0 # noqa: PLC0415
        from ..models.end_user_portal_access import EndUserPortalAccess # noqa: PLC0415
        d = dict(src_dict)
        def _parse_process_summary(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        process_summary = _parse_process_summary(d.pop("processSummary"))


        def _parse_outage_process_summary(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        outage_process_summary = _parse_outage_process_summary(d.pop("outageProcessSummary"))


        def _parse_contact_phone(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        contact_phone = _parse_contact_phone(d.pop("contactPhone"))


        def _parse_contact_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        contact_email = _parse_contact_email(d.pop("contactEmail"))


        def _parse_contact_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        contact_url = _parse_contact_url(d.pop("contactUrl"))


        def _parse_contact_postal_address(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        contact_postal_address = _parse_contact_postal_address(d.pop("contactPostalAddress"))


        def _parse_hours(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        hours = _parse_hours(d.pop("hours"))


        def _parse_outage_procedures_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        outage_procedures_url = _parse_outage_procedures_url(d.pop("outageProceduresUrl"))


        def _parse_outage_updates(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        outage_updates = _parse_outage_updates(d.pop("outageUpdates"))


        def _parse_outage_information(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        outage_information = _parse_outage_information(d.pop("outageInformation"))


        def _parse_outage_remedies(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        outage_remedies = _parse_outage_remedies(d.pop("outageRemedies"))


        def _parse_outage_bulk_offer(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        outage_bulk_offer = _parse_outage_bulk_offer(d.pop("outageBulkOffer"))


        def _parse_outage_report_link(data: object) -> ComplaintsProcessOutageReportLinkType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                outage_report_link_type_0 = ComplaintsProcessOutageReportLinkType0.from_dict(data)



                return outage_report_link_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ComplaintsProcessOutageReportLinkType0 | None, data)

        outage_report_link = _parse_outage_report_link(d.pop("outageReportLink"))


        def _parse_approval(data: object) -> ComplaintsProcessApprovalType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                approval_type_0 = ComplaintsProcessApprovalType0.from_dict(data)



                return approval_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ComplaintsProcessApprovalType0 | None, data)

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

        put_compliance_complaints_process_response_200_result = cls(
            process_summary=process_summary,
            outage_process_summary=outage_process_summary,
            contact_phone=contact_phone,
            contact_email=contact_email,
            contact_url=contact_url,
            contact_postal_address=contact_postal_address,
            hours=hours,
            outage_procedures_url=outage_procedures_url,
            outage_updates=outage_updates,
            outage_information=outage_information,
            outage_remedies=outage_remedies,
            outage_bulk_offer=outage_bulk_offer,
            outage_report_link=outage_report_link,
            approval=approval,
            published_at=published_at,
            ready_to_publish=ready_to_publish,
            outstanding=outstanding,
            portal_url=portal_url,
            end_user_access=end_user_access,
            approval_revoked=approval_revoked,
        )


        put_compliance_complaints_process_response_200_result.additional_properties = d
        return put_compliance_complaints_process_response_200_result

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
