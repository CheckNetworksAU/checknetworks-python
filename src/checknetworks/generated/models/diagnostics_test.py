from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.diagnostics_test_status import check_diagnostics_test_status
from ..models.diagnostics_test_status import DiagnosticsTestStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.diagnostics_test_parameters import DiagnosticsTestParameters
  from ..models.diagnostics_test_result import DiagnosticsTestResult
  from ..models.diagnostics_test_specification_ref import DiagnosticsTestSpecificationRef
  from ..models.execution_date import ExecutionDate
  from ..models.resource_reference import ResourceReference
  from ..models.service_reference import ServiceReference





T = TypeVar("T", bound="DiagnosticsTest")



@_attrs_define
class DiagnosticsTest:
    """ 
        Attributes:
            id (str | Unset): Unique nbn identifier for this diagnostic test process Example: WRI000000000000.
            status (DiagnosticsTestStatus | Unset): Status of the request Example: Acknowledged.
            external_id (str | Unset): RSP Reference ID. Will be echoed back in notifications if supplied. Example:
                ABC12345678910-001.
            service_ref (ServiceReference | Unset):
            resource_ref (ResourceReference | Unset):
            test_parameters (DiagnosticsTestParameters | Unset):
            test_specification_ref (DiagnosticsTestSpecificationRef | Unset):
            execution_date (ExecutionDate | Unset):
            service_test_results (list[DiagnosticsTestResult] | Unset):
     """

    id: str | Unset = UNSET
    status: DiagnosticsTestStatus | Unset = UNSET
    external_id: str | Unset = UNSET
    service_ref: ServiceReference | Unset = UNSET
    resource_ref: ResourceReference | Unset = UNSET
    test_parameters: DiagnosticsTestParameters | Unset = UNSET
    test_specification_ref: DiagnosticsTestSpecificationRef | Unset = UNSET
    execution_date: ExecutionDate | Unset = UNSET
    service_test_results: list[DiagnosticsTestResult] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.diagnostics_test_parameters import DiagnosticsTestParameters # noqa: PLC0415
        from ..models.diagnostics_test_result import DiagnosticsTestResult # noqa: PLC0415
        from ..models.diagnostics_test_specification_ref import DiagnosticsTestSpecificationRef # noqa: PLC0415
        from ..models.execution_date import ExecutionDate # noqa: PLC0415
        from ..models.resource_reference import ResourceReference # noqa: PLC0415
        from ..models.service_reference import ServiceReference # noqa: PLC0415
        id = self.id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        external_id = self.external_id

        service_ref: dict[str, Any] | Unset = UNSET
        if not isinstance(self.service_ref, Unset):
            service_ref = self.service_ref.to_dict()

        resource_ref: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resource_ref, Unset):
            resource_ref = self.resource_ref.to_dict()

        test_parameters: dict[str, Any] | Unset = UNSET
        if not isinstance(self.test_parameters, Unset):
            test_parameters = self.test_parameters.to_dict()

        test_specification_ref: dict[str, Any] | Unset = UNSET
        if not isinstance(self.test_specification_ref, Unset):
            test_specification_ref = self.test_specification_ref.to_dict()

        execution_date: dict[str, Any] | Unset = UNSET
        if not isinstance(self.execution_date, Unset):
            execution_date = self.execution_date.to_dict()

        service_test_results: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.service_test_results, Unset):
            service_test_results = []
            for service_test_results_item_data in self.service_test_results:
                service_test_results_item = service_test_results_item_data.to_dict()
                service_test_results.append(service_test_results_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if status is not UNSET:
            field_dict["status"] = status
        if external_id is not UNSET:
            field_dict["externalId"] = external_id
        if service_ref is not UNSET:
            field_dict["serviceRef"] = service_ref
        if resource_ref is not UNSET:
            field_dict["resourceRef"] = resource_ref
        if test_parameters is not UNSET:
            field_dict["testParameters"] = test_parameters
        if test_specification_ref is not UNSET:
            field_dict["testSpecificationRef"] = test_specification_ref
        if execution_date is not UNSET:
            field_dict["executionDate"] = execution_date
        if service_test_results is not UNSET:
            field_dict["serviceTestResults"] = service_test_results

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.diagnostics_test_parameters import DiagnosticsTestParameters # noqa: PLC0415
        from ..models.diagnostics_test_result import DiagnosticsTestResult # noqa: PLC0415
        from ..models.diagnostics_test_specification_ref import DiagnosticsTestSpecificationRef # noqa: PLC0415
        from ..models.execution_date import ExecutionDate # noqa: PLC0415
        from ..models.resource_reference import ResourceReference # noqa: PLC0415
        from ..models.service_reference import ServiceReference # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _status = d.pop("status", UNSET)
        status: DiagnosticsTestStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_diagnostics_test_status(_status)




        external_id = d.pop("externalId", UNSET)

        _service_ref = d.pop("serviceRef", UNSET)
        service_ref: ServiceReference | Unset
        if isinstance(_service_ref,  Unset):
            service_ref = UNSET
        else:
            service_ref = ServiceReference.from_dict(_service_ref)




        _resource_ref = d.pop("resourceRef", UNSET)
        resource_ref: ResourceReference | Unset
        if isinstance(_resource_ref,  Unset):
            resource_ref = UNSET
        else:
            resource_ref = ResourceReference.from_dict(_resource_ref)




        _test_parameters = d.pop("testParameters", UNSET)
        test_parameters: DiagnosticsTestParameters | Unset
        if isinstance(_test_parameters,  Unset):
            test_parameters = UNSET
        else:
            test_parameters = DiagnosticsTestParameters.from_dict(_test_parameters)




        _test_specification_ref = d.pop("testSpecificationRef", UNSET)
        test_specification_ref: DiagnosticsTestSpecificationRef | Unset
        if isinstance(_test_specification_ref,  Unset):
            test_specification_ref = UNSET
        else:
            test_specification_ref = DiagnosticsTestSpecificationRef.from_dict(_test_specification_ref)




        _execution_date = d.pop("executionDate", UNSET)
        execution_date: ExecutionDate | Unset
        if isinstance(_execution_date,  Unset):
            execution_date = UNSET
        else:
            execution_date = ExecutionDate.from_dict(_execution_date)




        _service_test_results = d.pop("serviceTestResults", UNSET)
        service_test_results: list[DiagnosticsTestResult] | Unset = UNSET
        if _service_test_results is not UNSET:
            service_test_results = []
            for service_test_results_item_data in _service_test_results:
                service_test_results_item = DiagnosticsTestResult.from_dict(service_test_results_item_data)



                service_test_results.append(service_test_results_item)


        diagnostics_test = cls(
            id=id,
            status=status,
            external_id=external_id,
            service_ref=service_ref,
            resource_ref=resource_ref,
            test_parameters=test_parameters,
            test_specification_ref=test_specification_ref,
            execution_date=execution_date,
            service_test_results=service_test_results,
        )


        diagnostics_test.additional_properties = d
        return diagnostics_test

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
