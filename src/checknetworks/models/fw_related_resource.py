from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.fw_related_resource_type import check_fw_related_resource_type
from ..models.fw_related_resource_type import FWRelatedResourceType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="FWRelatedResource")



@_attrs_define
class FWRelatedResource:
    """ 
        Attributes:
            type_ (FWRelatedResourceType):  Example: NTD.
            id (str | Unset): Unique ID for the resource
            hardware_version (str | Unset): The hardware version of the resource
     """

    type_: FWRelatedResourceType
    id: str | Unset = UNSET
    hardware_version: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_: str = self.type_

        id = self.id

        hardware_version = self.hardware_version


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "@type": type_,
        })
        if id is not UNSET:
            field_dict["id"] = id
        if hardware_version is not UNSET:
            field_dict["hardwareVersion"] = hardware_version

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = check_fw_related_resource_type(d.pop("@type"))




        id = d.pop("id", UNSET)

        hardware_version = d.pop("hardwareVersion", UNSET)

        fw_related_resource = cls(
            type_=type_,
            id=id,
            hardware_version=hardware_version,
        )


        fw_related_resource.additional_properties = d
        return fw_related_resource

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
