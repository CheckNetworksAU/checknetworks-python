from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.telemetry_related_service_referred_type import check_telemetry_related_service_referred_type
from ..models.telemetry_related_service_referred_type import TelemetryRelatedServiceReferredType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="TelemetryRelatedService")



@_attrs_define
class TelemetryRelatedService:
    """ 
        Attributes:
            id (str | Unset):
            referred_type (TelemetryRelatedServiceReferredType | Unset):  Example: AVC.
     """

    id: str | Unset = UNSET
    referred_type: TelemetryRelatedServiceReferredType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        referred_type: str | Unset = UNSET
        if not isinstance(self.referred_type, Unset):
            referred_type = self.referred_type



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if referred_type is not UNSET:
            field_dict["@referredType"] = referred_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _referred_type = d.pop("@referredType", UNSET)
        referred_type: TelemetryRelatedServiceReferredType | Unset
        if isinstance(_referred_type,  Unset):
            referred_type = UNSET
        else:
            referred_type = check_telemetry_related_service_referred_type(_referred_type)




        telemetry_related_service = cls(
            id=id,
            referred_type=referred_type,
        )


        telemetry_related_service.additional_properties = d
        return telemetry_related_service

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
