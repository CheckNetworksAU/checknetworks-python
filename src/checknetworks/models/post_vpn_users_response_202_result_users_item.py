from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_vpn_users_response_202_result_users_item_state import check_post_vpn_users_response_202_result_users_item_state
from ..models.post_vpn_users_response_202_result_users_item_state import PostVpnUsersResponse202ResultUsersItemState
from typing import cast






T = TypeVar("T", bound="PostVpnUsersResponse202ResultUsersItem")



@_attrs_define
class PostVpnUsersResponse202ResultUsersItem:
    """ 
        Attributes:
            display_name (str):
            state (PostVpnUsersResponse202ResultUsersItemState):
     """

    display_name: str
    state: PostVpnUsersResponse202ResultUsersItemState
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        display_name = self.display_name

        state: str = self.state


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "displayName": display_name,
            "state": state,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        display_name = d.pop("displayName")

        state = check_post_vpn_users_response_202_result_users_item_state(d.pop("state"))




        post_vpn_users_response_202_result_users_item = cls(
            display_name=display_name,
            state=state,
        )


        post_vpn_users_response_202_result_users_item.additional_properties = d
        return post_vpn_users_response_202_result_users_item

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
