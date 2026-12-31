from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="PortInRequestConsents")



@_attrs_define
class PortInRequestConsents:
    """ 
        Attributes:
            transfer_information (bool): Must be `true`: you have given the end customer the information the TCP Code asks
                for before their number moves. The port form shows the wording to give them, in your name, and we keep it with
                the port.
            terms (bool): Must be `true`.
            porting_authority (bool | Unset): Must be `true`, unless `authorityHolder` is sent.
            authorised_agent (bool | Unset): Recommended.
     """

    transfer_information: bool
    terms: bool
    porting_authority: bool | Unset = UNSET
    authorised_agent: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        transfer_information = self.transfer_information

        terms = self.terms

        porting_authority = self.porting_authority

        authorised_agent = self.authorised_agent


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "transferInformation": transfer_information,
            "terms": terms,
        })
        if porting_authority is not UNSET:
            field_dict["portingAuthority"] = porting_authority
        if authorised_agent is not UNSET:
            field_dict["authorisedAgent"] = authorised_agent

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        transfer_information = d.pop("transferInformation")

        terms = d.pop("terms")

        porting_authority = d.pop("portingAuthority", UNSET)

        authorised_agent = d.pop("authorisedAgent", UNSET)

        port_in_request_consents = cls(
            transfer_information=transfer_information,
            terms=terms,
            porting_authority=porting_authority,
            authorised_agent=authorised_agent,
        )


        port_in_request_consents.additional_properties = d
        return port_in_request_consents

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
