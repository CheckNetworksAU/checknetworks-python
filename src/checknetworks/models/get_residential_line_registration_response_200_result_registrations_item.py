from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="GetResidentialLineRegistrationResponse200ResultRegistrationsItem")



@_attrs_define
class GetResidentialLineRegistrationResponse200ResultRegistrationsItem:
    """ 
        Attributes:
            aor (str | Unset): The SIP Address of Record the registration is bound to. Example:
                r800321-3fa9c1@sip.checknetworks.tel.
            contact (str | Unset): The registered SIP contact URI. Example: sip:r800321-3fa9c1@203.0.113.10:5060.
            source_ip (str | Unset): The source address the REGISTER was received from. Example: 203.0.113.10.
            user_agent (str | Unset): The registering device's SIP User-Agent. Example: MyATA/1.2.
            expires_at (datetime.datetime | Unset): When this registration expires.
     """

    aor: str | Unset = UNSET
    contact: str | Unset = UNSET
    source_ip: str | Unset = UNSET
    user_agent: str | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        aor = self.aor

        contact = self.contact

        source_ip = self.source_ip

        user_agent = self.user_agent

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if aor is not UNSET:
            field_dict["aor"] = aor
        if contact is not UNSET:
            field_dict["contact"] = contact
        if source_ip is not UNSET:
            field_dict["sourceIp"] = source_ip
        if user_agent is not UNSET:
            field_dict["userAgent"] = user_agent
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        aor = d.pop("aor", UNSET)

        contact = d.pop("contact", UNSET)

        source_ip = d.pop("sourceIp", UNSET)

        user_agent = d.pop("userAgent", UNSET)

        _expires_at = d.pop("expiresAt", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at,  Unset):
            expires_at = UNSET
        else:
            expires_at = datetime.datetime.fromisoformat(_expires_at)




        get_residential_line_registration_response_200_result_registrations_item = cls(
            aor=aor,
            contact=contact,
            source_ip=source_ip,
            user_agent=user_agent,
            expires_at=expires_at,
        )


        get_residential_line_registration_response_200_result_registrations_item.additional_properties = d
        return get_residential_line_registration_response_200_result_registrations_item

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
