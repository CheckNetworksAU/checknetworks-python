from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_data_service_ipv_4_body_type import check_post_data_service_ipv_4_body_type
from ..models.post_data_service_ipv_4_body_type import PostDataServiceIpv4BodyType
from typing import cast






T = TypeVar("T", bound="PostDataServiceIpv4Body")



@_attrs_define
class PostDataServiceIpv4Body:
    """ 
        Attributes:
            type_ (PostDataServiceIpv4BodyType): The IPv4 type you want. Example: dynamic.
     """

    type_: PostDataServiceIpv4BodyType
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_: str = self.type_


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = check_post_data_service_ipv_4_body_type(d.pop("type"))




        post_data_service_ipv_4_body = cls(
            type_=type_,
        )


        post_data_service_ipv_4_body.additional_properties = d
        return post_data_service_ipv_4_body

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
