from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_data_radius_realm_response_202_result_status import check_post_data_radius_realm_response_202_result_status
from ..models.post_data_radius_realm_response_202_result_status import PostDataRadiusRealmResponse202ResultStatus
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PostDataRadiusRealmResponse202Result")



@_attrs_define
class PostDataRadiusRealmResponse202Result:
    """ 
        Attributes:
            realm (str | Unset):  Example: example.net.au.
            status (PostDataRadiusRealmResponse202ResultStatus | Unset):
            message (str | Unset):
     """

    realm: str | Unset = UNSET
    status: PostDataRadiusRealmResponse202ResultStatus | Unset = UNSET
    message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        realm = self.realm

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        message = self.message


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if realm is not UNSET:
            field_dict["realm"] = realm
        if status is not UNSET:
            field_dict["status"] = status
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        realm = d.pop("realm", UNSET)

        _status = d.pop("status", UNSET)
        status: PostDataRadiusRealmResponse202ResultStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_post_data_radius_realm_response_202_result_status(_status)




        message = d.pop("message", UNSET)

        post_data_radius_realm_response_202_result = cls(
            realm=realm,
            status=status,
            message=message,
        )


        post_data_radius_realm_response_202_result.additional_properties = d
        return post_data_radius_realm_response_202_result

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
