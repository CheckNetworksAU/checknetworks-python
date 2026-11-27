from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="UpdateEndUserSettingsBody")



@_attrs_define
class UpdateEndUserSettingsBody:
    """ 
        Attributes:
            block_international_inbound (bool | Unset):
            allow_nz_inbound (bool | Unset):
            billing_sms (bool | Unset):
            is_billed (bool | Unset):
            allow_api_keys (bool | Unset):
     """

    block_international_inbound: bool | Unset = UNSET
    allow_nz_inbound: bool | Unset = UNSET
    billing_sms: bool | Unset = UNSET
    is_billed: bool | Unset = UNSET
    allow_api_keys: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        block_international_inbound = self.block_international_inbound

        allow_nz_inbound = self.allow_nz_inbound

        billing_sms = self.billing_sms

        is_billed = self.is_billed

        allow_api_keys = self.allow_api_keys


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if block_international_inbound is not UNSET:
            field_dict["blockInternationalInbound"] = block_international_inbound
        if allow_nz_inbound is not UNSET:
            field_dict["allowNzInbound"] = allow_nz_inbound
        if billing_sms is not UNSET:
            field_dict["billingSms"] = billing_sms
        if is_billed is not UNSET:
            field_dict["isBilled"] = is_billed
        if allow_api_keys is not UNSET:
            field_dict["allowApiKeys"] = allow_api_keys

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        block_international_inbound = d.pop("blockInternationalInbound", UNSET)

        allow_nz_inbound = d.pop("allowNzInbound", UNSET)

        billing_sms = d.pop("billingSms", UNSET)

        is_billed = d.pop("isBilled", UNSET)

        allow_api_keys = d.pop("allowApiKeys", UNSET)

        update_end_user_settings_body = cls(
            block_international_inbound=block_international_inbound,
            allow_nz_inbound=allow_nz_inbound,
            billing_sms=billing_sms,
            is_billed=is_billed,
            allow_api_keys=allow_api_keys,
        )


        update_end_user_settings_body.additional_properties = d
        return update_end_user_settings_body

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
