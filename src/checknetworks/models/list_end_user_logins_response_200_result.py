from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.end_user_login import EndUserLogin
  from ..models.end_user_login_invite import EndUserLoginInvite





T = TypeVar("T", bound="ListEndUserLoginsResponse200Result")



@_attrs_define
class ListEndUserLoginsResponse200Result:
    """ 
        Attributes:
            logins (list[EndUserLogin]):
            invites (list[EndUserLoginInvite]):
     """

    logins: list[EndUserLogin]
    invites: list[EndUserLoginInvite]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_login import EndUserLogin # noqa: PLC0415
        from ..models.end_user_login_invite import EndUserLoginInvite # noqa: PLC0415
        logins = []
        for logins_item_data in self.logins:
            logins_item = logins_item_data.to_dict()
            logins.append(logins_item)



        invites = []
        for invites_item_data in self.invites:
            invites_item = invites_item_data.to_dict()
            invites.append(invites_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "logins": logins,
            "invites": invites,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.end_user_login import EndUserLogin # noqa: PLC0415
        from ..models.end_user_login_invite import EndUserLoginInvite # noqa: PLC0415
        d = dict(src_dict)
        logins = []
        _logins = d.pop("logins")
        for logins_item_data in (_logins):
            logins_item = EndUserLogin.from_dict(logins_item_data)



            logins.append(logins_item)


        invites = []
        _invites = d.pop("invites")
        for invites_item_data in (_invites):
            invites_item = EndUserLoginInvite.from_dict(invites_item_data)



            invites.append(invites_item)


        list_end_user_logins_response_200_result = cls(
            logins=logins,
            invites=invites,
        )


        list_end_user_logins_response_200_result.additional_properties = d
        return list_end_user_logins_response_200_result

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
