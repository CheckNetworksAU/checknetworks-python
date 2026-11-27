from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="SiteAccess")



@_attrs_define
class SiteAccess:
    """ 
        Attributes:
            trading_name (str | Unset): The name that the organization trades under. Example: Business Name Inc..
            induction_required (bool | Unset): Is site induction required to access the site?
            security_required (bool | Unset): Is security required to access the site?
            current_white_card (bool | Unset): Is a white card required to access the site?
            security_clearance (bool | Unset): Is security clearance required to access the site?
            site_access_clearance (bool | Unset): Is site access clearance required to access the site?
            additional_details (str | Unset): Additional details that may be required for on site. Example: Enter through
                the door at the end of the rainbow. Knock four times..
     """

    trading_name: str | Unset = UNSET
    induction_required: bool | Unset = UNSET
    security_required: bool | Unset = UNSET
    current_white_card: bool | Unset = UNSET
    security_clearance: bool | Unset = UNSET
    site_access_clearance: bool | Unset = UNSET
    additional_details: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        trading_name = self.trading_name

        induction_required = self.induction_required

        security_required = self.security_required

        current_white_card = self.current_white_card

        security_clearance = self.security_clearance

        site_access_clearance = self.site_access_clearance

        additional_details = self.additional_details


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if trading_name is not UNSET:
            field_dict["tradingName"] = trading_name
        if induction_required is not UNSET:
            field_dict["inductionRequired"] = induction_required
        if security_required is not UNSET:
            field_dict["securityRequired"] = security_required
        if current_white_card is not UNSET:
            field_dict["currentWhiteCard"] = current_white_card
        if security_clearance is not UNSET:
            field_dict["securityClearance"] = security_clearance
        if site_access_clearance is not UNSET:
            field_dict["siteAccessClearance"] = site_access_clearance
        if additional_details is not UNSET:
            field_dict["additionalDetails"] = additional_details

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        trading_name = d.pop("tradingName", UNSET)

        induction_required = d.pop("inductionRequired", UNSET)

        security_required = d.pop("securityRequired", UNSET)

        current_white_card = d.pop("currentWhiteCard", UNSET)

        security_clearance = d.pop("securityClearance", UNSET)

        site_access_clearance = d.pop("siteAccessClearance", UNSET)

        additional_details = d.pop("additionalDetails", UNSET)

        site_access = cls(
            trading_name=trading_name,
            induction_required=induction_required,
            security_required=security_required,
            current_white_card=current_white_card,
            security_clearance=security_clearance,
            site_access_clearance=site_access_clearance,
            additional_details=additional_details,
        )


        site_access.additional_properties = d
        return site_access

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
