from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.service_test_status import check_service_test_status
from ..models.service_test_status import ServiceTestStatus
from ..models.service_test_type import check_service_test_type
from ..models.service_test_type import ServiceTestType
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.service_test_execution_date import ServiceTestExecutionDate
  from ..models.service_test_related_service import ServiceTestRelatedService
  from ..models.service_test_results import ServiceTestResults
  from ..models.service_test_specification import ServiceTestSpecification





T = TypeVar("T", bound="ServiceTest")



@_attrs_define
class ServiceTest:
    """ 
        Attributes:
            id (str): The unique identifier of the service test record Example: TRI000000000000.
            status (ServiceTestStatus | Unset): The current state of the service test Example: InProgress.
            type_ (ServiceTestType | Unset): The service test type Example: serviceTestPulse.
            service_ref (ServiceTestRelatedService | Unset):
            test_specification_ref (ServiceTestSpecification | Unset):
            execution_date (ServiceTestExecutionDate | Unset):
            servicetest_results (list[ServiceTestResults] | Unset):
     """

    id: str
    status: ServiceTestStatus | Unset = UNSET
    type_: ServiceTestType | Unset = UNSET
    service_ref: ServiceTestRelatedService | Unset = UNSET
    test_specification_ref: ServiceTestSpecification | Unset = UNSET
    execution_date: ServiceTestExecutionDate | Unset = UNSET
    servicetest_results: list[ServiceTestResults] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.service_test_execution_date import ServiceTestExecutionDate # noqa: PLC0415
        from ..models.service_test_related_service import ServiceTestRelatedService # noqa: PLC0415
        from ..models.service_test_results import ServiceTestResults # noqa: PLC0415
        from ..models.service_test_specification import ServiceTestSpecification # noqa: PLC0415
        id = self.id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        service_ref: dict[str, Any] | Unset = UNSET
        if not isinstance(self.service_ref, Unset):
            service_ref = self.service_ref.to_dict()

        test_specification_ref: dict[str, Any] | Unset = UNSET
        if not isinstance(self.test_specification_ref, Unset):
            test_specification_ref = self.test_specification_ref.to_dict()

        execution_date: dict[str, Any] | Unset = UNSET
        if not isinstance(self.execution_date, Unset):
            execution_date = self.execution_date.to_dict()

        servicetest_results: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.servicetest_results, Unset):
            servicetest_results = []
            for servicetest_results_item_data in self.servicetest_results:
                servicetest_results_item = servicetest_results_item_data.to_dict()
                servicetest_results.append(servicetest_results_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
        })
        if status is not UNSET:
            field_dict["status"] = status
        if type_ is not UNSET:
            field_dict["@type"] = type_
        if service_ref is not UNSET:
            field_dict["serviceRef"] = service_ref
        if test_specification_ref is not UNSET:
            field_dict["testSpecificationRef"] = test_specification_ref
        if execution_date is not UNSET:
            field_dict["executionDate"] = execution_date
        if servicetest_results is not UNSET:
            field_dict["servicetestResults"] = servicetest_results

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_test_execution_date import ServiceTestExecutionDate # noqa: PLC0415
        from ..models.service_test_related_service import ServiceTestRelatedService # noqa: PLC0415
        from ..models.service_test_results import ServiceTestResults # noqa: PLC0415
        from ..models.service_test_specification import ServiceTestSpecification # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        _status = d.pop("status", UNSET)
        status: ServiceTestStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_service_test_status(_status)




        _type_ = d.pop("@type", UNSET)
        type_: ServiceTestType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_service_test_type(_type_)




        _service_ref = d.pop("serviceRef", UNSET)
        service_ref: ServiceTestRelatedService | Unset
        if isinstance(_service_ref,  Unset):
            service_ref = UNSET
        else:
            service_ref = ServiceTestRelatedService.from_dict(_service_ref)




        _test_specification_ref = d.pop("testSpecificationRef", UNSET)
        test_specification_ref: ServiceTestSpecification | Unset
        if isinstance(_test_specification_ref,  Unset):
            test_specification_ref = UNSET
        else:
            test_specification_ref = ServiceTestSpecification.from_dict(_test_specification_ref)




        _execution_date = d.pop("executionDate", UNSET)
        execution_date: ServiceTestExecutionDate | Unset
        if isinstance(_execution_date,  Unset):
            execution_date = UNSET
        else:
            execution_date = ServiceTestExecutionDate.from_dict(_execution_date)




        _servicetest_results = d.pop("servicetestResults", UNSET)
        servicetest_results: list[ServiceTestResults] | Unset = UNSET
        if _servicetest_results is not UNSET:
            servicetest_results = []
            for servicetest_results_item_data in _servicetest_results:
                servicetest_results_item = ServiceTestResults.from_dict(servicetest_results_item_data)



                servicetest_results.append(servicetest_results_item)


        service_test = cls(
            id=id,
            status=status,
            type_=type_,
            service_ref=service_ref,
            test_specification_ref=test_specification_ref,
            execution_date=execution_date,
            servicetest_results=servicetest_results,
        )


        service_test.additional_properties = d
        return service_test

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
