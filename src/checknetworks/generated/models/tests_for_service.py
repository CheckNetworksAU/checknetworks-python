from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.diagnostic_test_listing import DiagnosticTestListing
  from ..models.service_reference import ServiceReference





T = TypeVar("T", bound="TestsForService")



@_attrs_define
class TestsForService:
    """ 
        Attributes:
            service_ref (ServiceReference):
            query_date_time (str | Unset): When the query was received
            count (int | Unset): How many tests are included in this result
            service_tests (list[DiagnosticTestListing] | Unset):
     """

    service_ref: ServiceReference
    query_date_time: str | Unset = UNSET
    count: int | Unset = UNSET
    service_tests: list[DiagnosticTestListing] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.diagnostic_test_listing import DiagnosticTestListing # noqa: PLC0415
        from ..models.service_reference import ServiceReference # noqa: PLC0415
        service_ref = self.service_ref.to_dict()

        query_date_time = self.query_date_time

        count = self.count

        service_tests: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.service_tests, Unset):
            service_tests = []
            for service_tests_item_data in self.service_tests:
                service_tests_item = service_tests_item_data.to_dict()
                service_tests.append(service_tests_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceRef": service_ref,
        })
        if query_date_time is not UNSET:
            field_dict["queryDateTime"] = query_date_time
        if count is not UNSET:
            field_dict["count"] = count
        if service_tests is not UNSET:
            field_dict["serviceTests"] = service_tests

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.diagnostic_test_listing import DiagnosticTestListing # noqa: PLC0415
        from ..models.service_reference import ServiceReference # noqa: PLC0415
        d = dict(src_dict)
        service_ref = ServiceReference.from_dict(d.pop("serviceRef"))




        query_date_time = d.pop("queryDateTime", UNSET)

        count = d.pop("count", UNSET)

        _service_tests = d.pop("serviceTests", UNSET)
        service_tests: list[DiagnosticTestListing] | Unset = UNSET
        if _service_tests is not UNSET:
            service_tests = []
            for service_tests_item_data in _service_tests:
                service_tests_item = DiagnosticTestListing.from_dict(service_tests_item_data)



                service_tests.append(service_tests_item)


        tests_for_service = cls(
            service_ref=service_ref,
            query_date_time=query_date_time,
            count=count,
            service_tests=service_tests,
        )


        tests_for_service.additional_properties = d
        return tests_for_service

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
