from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.telemetry_specification_specification_type import check_telemetry_specification_specification_type
from ..models.telemetry_specification_specification_type import TelemetrySpecificationSpecificationType
from ..models.telemetry_specification_type import check_telemetry_specification_type
from ..models.telemetry_specification_type import TelemetrySpecificationType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="TelemetrySpecification")



@_attrs_define
class TelemetrySpecification:
    """ 
        Attributes:
            id (str | Unset):
            description (str | Unset):
            href (str | Unset):
            version (str | Unset):
            type_ (TelemetrySpecificationType | Unset):  Example: FTTC.
            specification_type (TelemetrySpecificationSpecificationType | Unset):  Example: Service Health Telemetry
                Template.
     """

    id: str | Unset = UNSET
    description: str | Unset = UNSET
    href: str | Unset = UNSET
    version: str | Unset = UNSET
    type_: TelemetrySpecificationType | Unset = UNSET
    specification_type: TelemetrySpecificationSpecificationType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        description = self.description

        href = self.href

        version = self.version

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        specification_type: str | Unset = UNSET
        if not isinstance(self.specification_type, Unset):
            specification_type = self.specification_type



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if description is not UNSET:
            field_dict["description"] = description
        if href is not UNSET:
            field_dict["href"] = href
        if version is not UNSET:
            field_dict["version"] = version
        if type_ is not UNSET:
            field_dict["@type"] = type_
        if specification_type is not UNSET:
            field_dict["specificationType"] = specification_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        description = d.pop("description", UNSET)

        href = d.pop("href", UNSET)

        version = d.pop("version", UNSET)

        _type_ = d.pop("@type", UNSET)
        type_: TelemetrySpecificationType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_telemetry_specification_type(_type_)




        _specification_type = d.pop("specificationType", UNSET)
        specification_type: TelemetrySpecificationSpecificationType | Unset
        if isinstance(_specification_type,  Unset):
            specification_type = UNSET
        else:
            specification_type = check_telemetry_specification_specification_type(_specification_type)




        telemetry_specification = cls(
            id=id,
            description=description,
            href=href,
            version=version,
            type_=type_,
            specification_type=specification_type,
        )


        telemetry_specification.additional_properties = d
        return telemetry_specification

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
