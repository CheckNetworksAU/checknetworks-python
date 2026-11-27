from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="EndUserSettings")



@_attrs_define
class EndUserSettings:
    """ An end user's own defaults for the calls to their lines, whether they get billing texts, and whether you bill them
    through the platform.

        Attributes:
            block_international_inbound (bool): Block calls from overseas numbers to their lines, by default.
            allow_nz_inbound (bool): While international calls are blocked, still let New Zealand (+64) callers through.
            billing_sms (bool): Whether they get the billing texts you have switched on. These are
                payment reminders, final notices, receipts and failed automatic
                payments. False when they asked you to stop them. Their billing emails
                still go.
            is_billed (bool): Whether you bill them through the platform. False for an end user you
                bill some other way. They get no bill from it, and their services need
                no retail price. What we bill you does not change. Every end user
                starts billed.
            allow_api_keys (bool): Whether API keys limited to this end user work. You make those keys
                under API Keys in the portal. False refuses every call they make. Every
                end user starts with it off.
     """

    block_international_inbound: bool
    allow_nz_inbound: bool
    billing_sms: bool
    is_billed: bool
    allow_api_keys: bool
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
            "blockInternationalInbound": block_international_inbound,
            "allowNzInbound": allow_nz_inbound,
            "billingSms": billing_sms,
            "isBilled": is_billed,
            "allowApiKeys": allow_api_keys,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        block_international_inbound = d.pop("blockInternationalInbound")

        allow_nz_inbound = d.pop("allowNzInbound")

        billing_sms = d.pop("billingSms")

        is_billed = d.pop("isBilled")

        allow_api_keys = d.pop("allowApiKeys")

        end_user_settings = cls(
            block_international_inbound=block_international_inbound,
            allow_nz_inbound=allow_nz_inbound,
            billing_sms=billing_sms,
            is_billed=is_billed,
            allow_api_keys=allow_api_keys,
        )


        end_user_settings.additional_properties = d
        return end_user_settings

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
