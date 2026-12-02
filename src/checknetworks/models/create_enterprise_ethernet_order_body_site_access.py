from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CreateEnterpriseEthernetOrderBodySiteAccess")



@_attrs_define
class CreateEnterpriseEthernetOrderBodySiteAccess:
    """ 
        Attributes:
            induction_required (bool | Unset):  Default: False.
            security_clearance (bool | Unset):  Default: False.
            heritage_site (bool | Unset):  Default: False.
            trading_name (None | str | Unset): The trading name at the premises.
            notes (None | str | Unset): Access notes for the installer.
     """

    induction_required: bool | Unset = False
    security_clearance: bool | Unset = False
    heritage_site: bool | Unset = False
    trading_name: None | str | Unset = UNSET
    notes: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        induction_required = self.induction_required

        security_clearance = self.security_clearance

        heritage_site = self.heritage_site

        trading_name: None | str | Unset
        if isinstance(self.trading_name, Unset):
            trading_name = UNSET
        else:
            trading_name = self.trading_name

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if induction_required is not UNSET:
            field_dict["inductionRequired"] = induction_required
        if security_clearance is not UNSET:
            field_dict["securityClearance"] = security_clearance
        if heritage_site is not UNSET:
            field_dict["heritageSite"] = heritage_site
        if trading_name is not UNSET:
            field_dict["tradingName"] = trading_name
        if notes is not UNSET:
            field_dict["notes"] = notes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        induction_required = d.pop("inductionRequired", UNSET)

        security_clearance = d.pop("securityClearance", UNSET)

        heritage_site = d.pop("heritageSite", UNSET)

        def _parse_trading_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trading_name = _parse_trading_name(d.pop("tradingName", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        create_enterprise_ethernet_order_body_site_access = cls(
            induction_required=induction_required,
            security_clearance=security_clearance,
            heritage_site=heritage_site,
            trading_name=trading_name,
            notes=notes,
        )


        create_enterprise_ethernet_order_body_site_access.additional_properties = d
        return create_enterprise_ethernet_order_body_site_access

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
