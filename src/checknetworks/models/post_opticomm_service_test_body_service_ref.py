from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_opticomm_service_test_body_service_ref_type import check_post_opticomm_service_test_body_service_ref_type
from ..models.post_opticomm_service_test_body_service_ref_type import PostOpticommServiceTestBodyServiceRefType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PostOpticommServiceTestBodyServiceRef")



@_attrs_define
class PostOpticommServiceTestBodyServiceRef:
    """ 
        Attributes:
            id (str):  Example: OAC000000250963.
            type_ (PostOpticommServiceTestBodyServiceRefType | Unset):
     """

    id: str
    type_: PostOpticommServiceTestBodyServiceRefType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
        })
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        _type_ = d.pop("type", UNSET)
        type_: PostOpticommServiceTestBodyServiceRefType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_post_opticomm_service_test_body_service_ref_type(_type_)




        post_opticomm_service_test_body_service_ref = cls(
            id=id,
            type_=type_,
        )


        post_opticomm_service_test_body_service_ref.additional_properties = d
        return post_opticomm_service_test_body_service_ref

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
