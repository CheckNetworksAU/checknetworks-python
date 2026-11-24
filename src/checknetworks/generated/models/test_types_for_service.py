from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.service_reference import ServiceReference





T = TypeVar("T", bound="TestTypesForService")



@_attrs_define
class TestTypesForService:
    """ 
        Attributes:
            service_ref (ServiceReference):
            query_date_time (str | Unset): When the query was received
            test_types (list[str] | Unset):
     """

    service_ref: ServiceReference
    query_date_time: str | Unset = UNSET
    test_types: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.service_reference import ServiceReference # noqa: PLC0415
        service_ref = self.service_ref.to_dict()

        query_date_time = self.query_date_time

        test_types: list[str] | Unset = UNSET
        if not isinstance(self.test_types, Unset):
            test_types = self.test_types




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceRef": service_ref,
        })
        if query_date_time is not UNSET:
            field_dict["queryDateTime"] = query_date_time
        if test_types is not UNSET:
            field_dict["testTypes"] = test_types

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_reference import ServiceReference # noqa: PLC0415
        d = dict(src_dict)
        service_ref = ServiceReference.from_dict(d.pop("serviceRef"))




        query_date_time = d.pop("queryDateTime", UNSET)

        test_types = cast(list[str], d.pop("testTypes", UNSET))


        test_types_for_service = cls(
            service_ref=service_ref,
            query_date_time=query_date_time,
            test_types=test_types,
        )


        test_types_for_service.additional_properties = d
        return test_types_for_service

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
