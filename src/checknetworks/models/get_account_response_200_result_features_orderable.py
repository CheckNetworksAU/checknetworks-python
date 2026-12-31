from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="GetAccountResponse200ResultFeaturesOrderable")



@_attrs_define
class GetAccountResponse200ResultFeaturesOrderable:
    """ Each product and whether your account may order it. A product that is `false` answers 403 on its order routes. Your
    account manager can enable it. A voice product that needs numbers is `false` while numbers are.

        Attributes:
            trunk (bool | Unset): SIP trunks.
            numbers (bool | Unset): Numbers and porting.
            pbx (bool | Unset): Hosted PBX.
            residential (bool | Unset): Residential lines.
            teams (bool | Unset): Teams Direct Routing.
            voice_api (bool | Unset): Voice API applications.
            data (bool | Unset): Data services and bundles.
            transit (bool | Unset): IP transit.
            vpn (bool | Unset): VPN.
     """

    trunk: bool | Unset = UNSET
    numbers: bool | Unset = UNSET
    pbx: bool | Unset = UNSET
    residential: bool | Unset = UNSET
    teams: bool | Unset = UNSET
    voice_api: bool | Unset = UNSET
    data: bool | Unset = UNSET
    transit: bool | Unset = UNSET
    vpn: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        trunk = self.trunk

        numbers = self.numbers

        pbx = self.pbx

        residential = self.residential

        teams = self.teams

        voice_api = self.voice_api

        data = self.data

        transit = self.transit

        vpn = self.vpn


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if trunk is not UNSET:
            field_dict["trunk"] = trunk
        if numbers is not UNSET:
            field_dict["numbers"] = numbers
        if pbx is not UNSET:
            field_dict["pbx"] = pbx
        if residential is not UNSET:
            field_dict["residential"] = residential
        if teams is not UNSET:
            field_dict["teams"] = teams
        if voice_api is not UNSET:
            field_dict["voiceApi"] = voice_api
        if data is not UNSET:
            field_dict["data"] = data
        if transit is not UNSET:
            field_dict["transit"] = transit
        if vpn is not UNSET:
            field_dict["vpn"] = vpn

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        trunk = d.pop("trunk", UNSET)

        numbers = d.pop("numbers", UNSET)

        pbx = d.pop("pbx", UNSET)

        residential = d.pop("residential", UNSET)

        teams = d.pop("teams", UNSET)

        voice_api = d.pop("voiceApi", UNSET)

        data = d.pop("data", UNSET)

        transit = d.pop("transit", UNSET)

        vpn = d.pop("vpn", UNSET)

        get_account_response_200_result_features_orderable = cls(
            trunk=trunk,
            numbers=numbers,
            pbx=pbx,
            residential=residential,
            teams=teams,
            voice_api=voice_api,
            data=data,
            transit=transit,
            vpn=vpn,
        )


        get_account_response_200_result_features_orderable.additional_properties = d
        return get_account_response_200_result_features_orderable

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
