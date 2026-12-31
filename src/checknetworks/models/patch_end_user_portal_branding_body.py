from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.patch_end_user_portal_branding_body_email_logo_position import check_patch_end_user_portal_branding_body_email_logo_position
from ..models.patch_end_user_portal_branding_body_email_logo_position import PatchEndUserPortalBrandingBodyEmailLogoPosition
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PatchEndUserPortalBrandingBody")



@_attrs_define
class PatchEndUserPortalBrandingBody:
    """ 
        Attributes:
            display_name (str | Unset):
            brand_color (None | str | Unset):
            support_email (None | str | Unset):
            support_phone (None | str | Unset):
            support_url (None | str | Unset):
            support_hours (None | str | Unset):
            after_hours_phone (None | str | Unset):
            billing_call_cost (None | str | Unset):
            pricing_contact (None | str | Unset):
            tickets_enabled (bool | Unset):
            email_logo_position (PatchEndUserPortalBrandingBodyEmailLogoPosition | Unset):
            status_page_name (None | str | Unset):
            status_page_brand_color (None | str | Unset):
            status_page_header_color (None | str | Unset):
     """

    display_name: str | Unset = UNSET
    brand_color: None | str | Unset = UNSET
    support_email: None | str | Unset = UNSET
    support_phone: None | str | Unset = UNSET
    support_url: None | str | Unset = UNSET
    support_hours: None | str | Unset = UNSET
    after_hours_phone: None | str | Unset = UNSET
    billing_call_cost: None | str | Unset = UNSET
    pricing_contact: None | str | Unset = UNSET
    tickets_enabled: bool | Unset = UNSET
    email_logo_position: PatchEndUserPortalBrandingBodyEmailLogoPosition | Unset = UNSET
    status_page_name: None | str | Unset = UNSET
    status_page_brand_color: None | str | Unset = UNSET
    status_page_header_color: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        display_name = self.display_name

        brand_color: None | str | Unset
        if isinstance(self.brand_color, Unset):
            brand_color = UNSET
        else:
            brand_color = self.brand_color

        support_email: None | str | Unset
        if isinstance(self.support_email, Unset):
            support_email = UNSET
        else:
            support_email = self.support_email

        support_phone: None | str | Unset
        if isinstance(self.support_phone, Unset):
            support_phone = UNSET
        else:
            support_phone = self.support_phone

        support_url: None | str | Unset
        if isinstance(self.support_url, Unset):
            support_url = UNSET
        else:
            support_url = self.support_url

        support_hours: None | str | Unset
        if isinstance(self.support_hours, Unset):
            support_hours = UNSET
        else:
            support_hours = self.support_hours

        after_hours_phone: None | str | Unset
        if isinstance(self.after_hours_phone, Unset):
            after_hours_phone = UNSET
        else:
            after_hours_phone = self.after_hours_phone

        billing_call_cost: None | str | Unset
        if isinstance(self.billing_call_cost, Unset):
            billing_call_cost = UNSET
        else:
            billing_call_cost = self.billing_call_cost

        pricing_contact: None | str | Unset
        if isinstance(self.pricing_contact, Unset):
            pricing_contact = UNSET
        else:
            pricing_contact = self.pricing_contact

        tickets_enabled = self.tickets_enabled

        email_logo_position: str | Unset = UNSET
        if not isinstance(self.email_logo_position, Unset):
            email_logo_position = self.email_logo_position


        status_page_name: None | str | Unset
        if isinstance(self.status_page_name, Unset):
            status_page_name = UNSET
        else:
            status_page_name = self.status_page_name

        status_page_brand_color: None | str | Unset
        if isinstance(self.status_page_brand_color, Unset):
            status_page_brand_color = UNSET
        else:
            status_page_brand_color = self.status_page_brand_color

        status_page_header_color: None | str | Unset
        if isinstance(self.status_page_header_color, Unset):
            status_page_header_color = UNSET
        else:
            status_page_header_color = self.status_page_header_color


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if brand_color is not UNSET:
            field_dict["brandColor"] = brand_color
        if support_email is not UNSET:
            field_dict["supportEmail"] = support_email
        if support_phone is not UNSET:
            field_dict["supportPhone"] = support_phone
        if support_url is not UNSET:
            field_dict["supportUrl"] = support_url
        if support_hours is not UNSET:
            field_dict["supportHours"] = support_hours
        if after_hours_phone is not UNSET:
            field_dict["afterHoursPhone"] = after_hours_phone
        if billing_call_cost is not UNSET:
            field_dict["billingCallCost"] = billing_call_cost
        if pricing_contact is not UNSET:
            field_dict["pricingContact"] = pricing_contact
        if tickets_enabled is not UNSET:
            field_dict["ticketsEnabled"] = tickets_enabled
        if email_logo_position is not UNSET:
            field_dict["emailLogoPosition"] = email_logo_position
        if status_page_name is not UNSET:
            field_dict["statusPageName"] = status_page_name
        if status_page_brand_color is not UNSET:
            field_dict["statusPageBrandColor"] = status_page_brand_color
        if status_page_header_color is not UNSET:
            field_dict["statusPageHeaderColor"] = status_page_header_color

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        display_name = d.pop("displayName", UNSET)

        def _parse_brand_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brand_color = _parse_brand_color(d.pop("brandColor", UNSET))


        def _parse_support_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        support_email = _parse_support_email(d.pop("supportEmail", UNSET))


        def _parse_support_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        support_phone = _parse_support_phone(d.pop("supportPhone", UNSET))


        def _parse_support_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        support_url = _parse_support_url(d.pop("supportUrl", UNSET))


        def _parse_support_hours(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        support_hours = _parse_support_hours(d.pop("supportHours", UNSET))


        def _parse_after_hours_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        after_hours_phone = _parse_after_hours_phone(d.pop("afterHoursPhone", UNSET))


        def _parse_billing_call_cost(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billing_call_cost = _parse_billing_call_cost(d.pop("billingCallCost", UNSET))


        def _parse_pricing_contact(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pricing_contact = _parse_pricing_contact(d.pop("pricingContact", UNSET))


        tickets_enabled = d.pop("ticketsEnabled", UNSET)

        _email_logo_position = d.pop("emailLogoPosition", UNSET)
        email_logo_position: PatchEndUserPortalBrandingBodyEmailLogoPosition | Unset
        if isinstance(_email_logo_position,  Unset):
            email_logo_position = UNSET
        else:
            email_logo_position = check_patch_end_user_portal_branding_body_email_logo_position(_email_logo_position)




        def _parse_status_page_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_page_name = _parse_status_page_name(d.pop("statusPageName", UNSET))


        def _parse_status_page_brand_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_page_brand_color = _parse_status_page_brand_color(d.pop("statusPageBrandColor", UNSET))


        def _parse_status_page_header_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_page_header_color = _parse_status_page_header_color(d.pop("statusPageHeaderColor", UNSET))


        patch_end_user_portal_branding_body = cls(
            display_name=display_name,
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
            status_page_name=status_page_name,
            status_page_brand_color=status_page_brand_color,
            status_page_header_color=status_page_header_color,
        )


        patch_end_user_portal_branding_body.additional_properties = d
        return patch_end_user_portal_branding_body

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
