from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="EnterpriseEthernetOrderSiteAccess")



@_attrs_define
class EnterpriseEthernetOrderSiteAccess:
    """ 
        Attributes:
            induction_required (bool):
            security_clearance (bool):
            heritage_site (bool):
            trading_name (None | str): The trading name at the premises.
            notes (None | str): Access notes for the installer.
     """

    induction_required: bool
    security_clearance: bool
    heritage_site: bool
    trading_name: None | str
    notes: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        induction_required = self.induction_required

        security_clearance = self.security_clearance

        heritage_site = self.heritage_site

        trading_name: None | str
        trading_name = self.trading_name

        notes: None | str
        notes = self.notes


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "inductionRequired": induction_required,
            "securityClearance": security_clearance,
            "heritageSite": heritage_site,
            "tradingName": trading_name,
            "notes": notes,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        induction_required = d.pop("inductionRequired")

        security_clearance = d.pop("securityClearance")

        heritage_site = d.pop("heritageSite")

        def _parse_trading_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        trading_name = _parse_trading_name(d.pop("tradingName"))


        def _parse_notes(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        notes = _parse_notes(d.pop("notes"))


        enterprise_ethernet_order_site_access = cls(
            induction_required=induction_required,
            security_clearance=security_clearance,
            heritage_site=heritage_site,
            trading_name=trading_name,
            notes=notes,
        )


        enterprise_ethernet_order_site_access.additional_properties = d
        return enterprise_ethernet_order_site_access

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
