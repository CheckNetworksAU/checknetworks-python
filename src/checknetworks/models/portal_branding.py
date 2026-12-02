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
    users are sent.

        Attributes:
            display_name (str): The brand name end users see. Empty until first set.
            brand_color (None | str): Filled under white text, so it must reach 4.5:1 contrast against
                white. Null uses the platform's colour.
            support_email (None | str):
            support_phone (None | str):
            support_url (None | str):
            support_hours (None | str): Free text, such as "Mon to Fri, 8am to 6pm", in the portal footer.
            after_hours_phone (None | str): A fault number for outside those hours, in the portal footer.
            tickets_enabled (bool): Whether end users may raise tickets in the end-user portal.
            email_logo_position (PortalBrandingEmailLogoPosition): Where the logo sits in emails to end users.
            logos (PortalBrandingLogos): Where to download each logo (with your token), or null when none is
                set.
            icon (None | str): Where to download the icon your end users see in their browser tab and
                on a phone's home screen (with your token), or null when none is set
                and the portal shows a plain neutral icon.
     """

    display_name: str
    brand_color: None | str
    support_email: None | str
    support_phone: None | str
    support_url: None | str
    support_hours: None | str
    after_hours_phone: None | str
    tickets_enabled: bool
    email_logo_position: PortalBrandingEmailLogoPosition
    logos: PortalBrandingLogos
    icon: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.portal_branding_logos import PortalBrandingLogos # noqa: PLC0415
        display_name = self.display_name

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

        tickets_enabled = self.tickets_enabled

        email_logo_position: str = self.email_logo_position

        logos = self.logos.to_dict()

        icon: None | str
        icon = self.icon


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "displayName": display_name,
            "brandColor": brand_color,
            "supportEmail": support_email,
            "supportPhone": support_phone,
            "supportUrl": support_url,
            "supportHours": support_hours,
            "afterHoursPhone": after_hours_phone,
            "ticketsEnabled": tickets_enabled,
            "emailLogoPosition": email_logo_position,
            "logos": logos,
            "icon": icon,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.portal_branding_logos import PortalBrandingLogos # noqa: PLC0415
        d = dict(src_dict)
        display_name = d.pop("displayName")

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


        tickets_enabled = d.pop("ticketsEnabled")

        email_logo_position = check_portal_branding_email_logo_position(d.pop("emailLogoPosition"))




        logos = PortalBrandingLogos.from_dict(d.pop("logos"))




        def _parse_icon(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        icon = _parse_icon(d.pop("icon"))


        portal_branding = cls(
            display_name=display_name,
            brand_color=brand_color,
            support_email=support_email,
            support_phone=support_phone,
            support_url=support_url,
            support_hours=support_hours,
            after_hours_phone=after_hours_phone,
            tickets_enabled=tickets_enabled,
            email_logo_position=email_logo_position,
            logos=logos,
            icon=icon,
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
