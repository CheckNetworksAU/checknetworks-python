from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="GetDataRadiusUsersResponse200ResultsItem")



@_attrs_define
class GetDataRadiusUsersResponse200ResultsItem:
    """ 
        Attributes:
            id (str):  Example: USR123456789011.
            username (str):  Example: smith-family@example.net.au.
            realm (None | str): Everything after the `@` in the username; null for a user with no realm. Example:
                example.net.au.
     """

    id: str
    username: str
    realm: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        username = self.username

        realm: None | str
        realm = self.realm


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "username": username,
            "realm": realm,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        username = d.pop("username")

        def _parse_realm(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        realm = _parse_realm(d.pop("realm"))


        get_data_radius_users_response_200_results_item = cls(
            id=id,
            username=username,
            realm=realm,
        )


        get_data_radius_users_response_200_results_item.additional_properties = d
        return get_data_radius_users_response_200_results_item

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
