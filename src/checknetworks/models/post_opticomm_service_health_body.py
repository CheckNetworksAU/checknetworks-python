from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_opticomm_service_health_body_specification_type import check_post_opticomm_service_health_body_specification_type
from ..models.post_opticomm_service_health_body_specification_type import PostOpticommServiceHealthBodySpecificationType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PostOpticommServiceHealthBody")



@_attrs_define
class PostOpticommServiceHealthBody:
    """ 
        Attributes:
            oac_id (str):  Example: OAC000000250963.
            specification_type (PostOpticommServiceHealthBodySpecificationType | Unset):
            external_id (str | Unset): Your reference for the request.
     """

    oac_id: str
    specification_type: PostOpticommServiceHealthBodySpecificationType | Unset = UNSET
    external_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        oac_id = self.oac_id

        specification_type: str | Unset = UNSET
        if not isinstance(self.specification_type, Unset):
            specification_type = self.specification_type


        external_id = self.external_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "oacId": oac_id,
        })
        if specification_type is not UNSET:
            field_dict["specificationType"] = specification_type
        if external_id is not UNSET:
            field_dict["externalId"] = external_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        oac_id = d.pop("oacId")

        _specification_type = d.pop("specificationType", UNSET)
        specification_type: PostOpticommServiceHealthBodySpecificationType | Unset
        if isinstance(_specification_type,  Unset):
            specification_type = UNSET
        else:
            specification_type = check_post_opticomm_service_health_body_specification_type(_specification_type)




        external_id = d.pop("externalId", UNSET)

        post_opticomm_service_health_body = cls(
            oac_id=oac_id,
            specification_type=specification_type,
            external_id=external_id,
        )


        post_opticomm_service_health_body.additional_properties = d
        return post_opticomm_service_health_body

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
