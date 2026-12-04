from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.service_reference_type import check_service_reference_type
from ..models.service_reference_type import ServiceReferenceType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ServiceReference")



@_attrs_define
class ServiceReference:
    """ 
        Attributes:
            type_ (ServiceReferenceType): Type of the resource to perform the test on. Refer to 'NPIS Test Specification
                Documentation' for values. Example: AVC.
            id (str | Unset): The network service ID (e.g. AVC ID) on which to perform the diagnostic test. For an
                Enterprise Ethernet service it is the OVC ID. Example: AVC000000000000.
     """

    type_: ServiceReferenceType
    id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_: str = self.type_

        id = self.id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
        })
        if id is not UNSET:
            field_dict["id"] = id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = check_service_reference_type(d.pop("type"))




        id = d.pop("id", UNSET)

        service_reference = cls(
            type_=type_,
            id=id,
        )


        service_reference.additional_properties = d
        return service_reference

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
