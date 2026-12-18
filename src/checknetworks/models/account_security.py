from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.account_security_sign_in_ip_allowlist_item import AccountSecuritySignInIpAllowlistItem





T = TypeVar("T", bound="AccountSecurity")



@_attrs_define
class AccountSecurity:
    """ Your account's security settings, as on Company Settings > Security. You can only read them here. An Owner or Admin
    changes them in the portal.

        Attributes:
            require_two_factor (bool): Always true. Every portal login must sign in with a second factor, an authenticator
                app or a passkey, and this can't be turned off.
            sign_in_ip_allowlist (list[AccountSecuritySignInIpAllowlistItem]): The addresses staff may sign in to the portal
                from. Empty means anywhere. This is the portal's list. Each API key has its own.
     """

    require_two_factor: bool
    sign_in_ip_allowlist: list[AccountSecuritySignInIpAllowlistItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.account_security_sign_in_ip_allowlist_item import AccountSecuritySignInIpAllowlistItem # noqa: PLC0415
        require_two_factor = self.require_two_factor

        sign_in_ip_allowlist = []
        for sign_in_ip_allowlist_item_data in self.sign_in_ip_allowlist:
            sign_in_ip_allowlist_item = sign_in_ip_allowlist_item_data.to_dict()
            sign_in_ip_allowlist.append(sign_in_ip_allowlist_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "requireTwoFactor": require_two_factor,
            "signInIpAllowlist": sign_in_ip_allowlist,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_security_sign_in_ip_allowlist_item import AccountSecuritySignInIpAllowlistItem # noqa: PLC0415
        d = dict(src_dict)
        require_two_factor = d.pop("requireTwoFactor")

        sign_in_ip_allowlist = []
        _sign_in_ip_allowlist = d.pop("signInIpAllowlist")
        for sign_in_ip_allowlist_item_data in (_sign_in_ip_allowlist):
            sign_in_ip_allowlist_item = AccountSecuritySignInIpAllowlistItem.from_dict(sign_in_ip_allowlist_item_data)



            sign_in_ip_allowlist.append(sign_in_ip_allowlist_item)


        account_security = cls(
            require_two_factor=require_two_factor,
            sign_in_ip_allowlist=sign_in_ip_allowlist,
        )


        account_security.additional_properties = d
        return account_security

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
