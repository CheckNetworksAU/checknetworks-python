from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.portal_branding_email_logo_position import check_portal_branding_email_logo_position
from ..models.portal_branding_email_logo_position import PortalBrandingEmailLogoPosition
from typing import cast

if TYPE_CHECKING:
  from ..models.portal_branding_logos import PortalBrandingLogos





T = TypeVar("T", bound="PortalBranding")



@_attrs_define
class PortalBranding:
    """ The end-user portal's branding, as Portal Branding shows it in the
    portal. The same values theme the end-user portal and the emails your end
    users are sent. The `statusPage` fields brand your own status page, as
    Branding & Domain shows them beside its switch; each falls back to the
    portal's.

        Attributes:
            display_name (str): The brand name end users see. Empty until first set. On an account with
                several brands, a live brand keeps this name until we approve the new
                one you send.
            new_display_name (None | str): The name waiting for us to approve, or null when none is.
            new_display_name_declined_reason (None | str): Why we declined the last new name, or null.
            brand_color (None | str): Filled under white text, so it must reach 4.5:1 contrast against
                white. Null uses the platform's colour.
            support_email (None | str):
            support_phone (None | str):
            support_url (None | str):
            support_hours (None | str): Free text, such as "Mon to Fri, 8am to 6pm", in the portal footer.
            after_hours_phone (None | str): A fault number for outside those hours, in the portal footer.
            billing_call_cost (None | str): What a call to `supportPhone` costs, in your words, printed on your end
                users' bills. Null says nothing about the cost.
            pricing_contact (None | str): Who your end users ask about prices, printed on their bills. Null when
                it is `supportPhone`.
            tickets_enabled (bool): Whether end users may raise tickets in the end-user portal.
            email_logo_position (PortalBrandingEmailLogoPosition): Where the logo sits in emails to end users.
            logos (PortalBrandingLogos): Where to download each logo (with your token), or null when none is
                set.
            icon (None | str): Where to download the icon your end users see in their browser tab and
                on a phone's home screen (with your token), or null when none is set
                and the portal shows a plain neutral icon.
            status_page_name (None | str): Your status page's name, such as "Acme Network Status", in its header
                and browser tab. Null uses `displayName`.
            status_page_brand_color (None | str): Your status page's buttons and links. It carries white text, so it must
                reach 4.5:1 contrast against white. Null uses `brandColor`. The colours
                that show each service's state (green, amber and red) never change.
            status_page_header_color (None | str): An optional background for your status page's header. Its text is white
                or dark ink, whichever reads on it, and one of them must reach 4.5:1.
                Null is a white header.
            status_page_favicon (None | str): Where to download your status page's favicon (with your token), or null
                when none is set and the page uses `icon`.
     """

    display_name: str
    new_display_name: None | str
    new_display_name_declined_reason: None | str
    brand_color: None | str
    support_email: None | str
    support_phone: None | str
    support_url: None | str
    support_hours: None | str
    after_hours_phone: None | str
    billing_call_cost: None | str
    pricing_contact: None | str
    tickets_enabled: bool
    email_logo_position: PortalBrandingEmailLogoPosition
    logos: PortalBrandingLogos
    icon: None | str
    status_page_name: None | str
    status_page_brand_color: None | str
    status_page_header_color: None | str
    status_page_favicon: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.portal_branding_logos import PortalBrandingLogos # noqa: PLC0415
        display_name = self.display_name

        new_display_name: None | str
        new_display_name = self.new_display_name

        new_display_name_declined_reason: None | str
        new_display_name_declined_reason = self.new_display_name_declined_reason

        brand_color: None | str
        brand_color = self.brand_color

        support_email: None | str
        support_email = self.support_email

        support_phone: None | str
        support_phone = self.support_phone

        support_url: None | str
        support_url = self.support_url

        support_hours: None | str
        support_hours = self.support_hours

        after_hours_phone: None | str
        after_hours_phone = self.after_hours_phone

        billing_call_cost: None | str
        billing_call_cost = self.billing_call_cost

        pricing_contact: None | str
        pricing_contact = self.pricing_contact

        tickets_enabled = self.tickets_enabled

        email_logo_position: str = self.email_logo_position

        logos = self.logos.to_dict()

        icon: None | str
        icon = self.icon

        status_page_name: None | str
        status_page_name = self.status_page_name

        status_page_brand_color: None | str
        status_page_brand_color = self.status_page_brand_color

        status_page_header_color: None | str
        status_page_header_color = self.status_page_header_color

        status_page_favicon: None | str
        status_page_favicon = self.status_page_favicon


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "displayName": display_name,
            "newDisplayName": new_display_name,
            "newDisplayNameDeclinedReason": new_display_name_declined_reason,
            "brandColor": brand_color,
            "supportEmail": support_email,
            "supportPhone": support_phone,
            "supportUrl": support_url,
            "supportHours": support_hours,
            "afterHoursPhone": after_hours_phone,
            "billingCallCost": billing_call_cost,
            "pricingContact": pricing_contact,
            "ticketsEnabled": tickets_enabled,
            "emailLogoPosition": email_logo_position,
            "logos": logos,
            "icon": icon,
            "statusPageName": status_page_name,
            "statusPageBrandColor": status_page_brand_color,
            "statusPageHeaderColor": status_page_header_color,
            "statusPageFavicon": status_page_favicon,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.portal_branding_logos import PortalBrandingLogos # noqa: PLC0415
        d = dict(src_dict)
        display_name = d.pop("displayName")

        def _parse_new_display_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        new_display_name = _parse_new_display_name(d.pop("newDisplayName"))


        def _parse_new_display_name_declined_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        new_display_name_declined_reason = _parse_new_display_name_declined_reason(d.pop("newDisplayNameDeclinedReason"))


        def _parse_brand_color(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        brand_color = _parse_brand_color(d.pop("brandColor"))


        def _parse_support_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        support_email = _parse_support_email(d.pop("supportEmail"))


        def _parse_support_phone(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        support_phone = _parse_support_phone(d.pop("supportPhone"))


        def _parse_support_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        support_url = _parse_support_url(d.pop("supportUrl"))


        def _parse_support_hours(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        support_hours = _parse_support_hours(d.pop("supportHours"))


        def _parse_after_hours_phone(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        after_hours_phone = _parse_after_hours_phone(d.pop("afterHoursPhone"))


        def _parse_billing_call_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        billing_call_cost = _parse_billing_call_cost(d.pop("billingCallCost"))


        def _parse_pricing_contact(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        pricing_contact = _parse_pricing_contact(d.pop("pricingContact"))


        tickets_enabled = d.pop("ticketsEnabled")

        email_logo_position = check_portal_branding_email_logo_position(d.pop("emailLogoPosition"))




        logos = PortalBrandingLogos.from_dict(d.pop("logos"))




        def _parse_icon(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        icon = _parse_icon(d.pop("icon"))


        def _parse_status_page_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status_page_name = _parse_status_page_name(d.pop("statusPageName"))


        def _parse_status_page_brand_color(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status_page_brand_color = _parse_status_page_brand_color(d.pop("statusPageBrandColor"))


        def _parse_status_page_header_color(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status_page_header_color = _parse_status_page_header_color(d.pop("statusPageHeaderColor"))


        def _parse_status_page_favicon(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status_page_favicon = _parse_status_page_favicon(d.pop("statusPageFavicon"))


        portal_branding = cls(
            display_name=display_name,
            new_display_name=new_display_name,
            new_display_name_declined_reason=new_display_name_declined_reason,
            brand_color=brand_color,
            support_email=support_email,
            support_phone=support_phone,
            support_url=support_url,
            support_hours=support_hours,
            after_hours_phone=after_hours_phone,
            billing_call_cost=billing_call_cost,
            pricing_contact=pricing_contact,
            tickets_enabled=tickets_enabled,
            email_logo_position=email_logo_position,
            logos=logos,
            icon=icon,
            status_page_name=status_page_name,
            status_page_brand_color=status_page_brand_color,
            status_page_header_color=status_page_header_color,
            status_page_favicon=status_page_favicon,
        )


        portal_branding.additional_properties = d
        return portal_branding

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
