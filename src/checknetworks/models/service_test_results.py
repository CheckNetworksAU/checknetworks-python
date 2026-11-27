from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.service_test_results_result import check_service_test_results_result
from ..models.service_test_results_result import ServiceTestResultsResult
from ..models.service_test_results_status import check_service_test_results_status
from ..models.service_test_results_status import ServiceTestResultsStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.service_test_result_error import ServiceTestResultError
  from ..models.service_test_result_measure import ServiceTestResultMeasure





T = TypeVar("T", bound="ServiceTestResults")



@_attrs_define
class ServiceTestResults:
    """ 
        Attributes:
            type_ (str | Unset): The name of the diagnostic test for which this result is for.
            status (ServiceTestResultsStatus | Unset): Status of the diagnostic test Results. Example: InProgress.
            result (ServiceTestResultsResult | Unset): Outcome of the test executed. Example: Passed.
            test_measure (list[ServiceTestResultMeasure] | Unset): The Service Test specific attributes are defined in the
                set of Service Health Pulse Attribute and Business Rules Specification for each technology.
            errors (list[ServiceTestResultError] | Unset): The Service Test specific attributes are defined in the set of
                Service Health Pulse Attribute and Business Rules Specification for each technology.
     """

    type_: str | Unset = UNSET
    status: ServiceTestResultsStatus | Unset = UNSET
    result: ServiceTestResultsResult | Unset = UNSET
    test_measure: list[ServiceTestResultMeasure] | Unset = UNSET
    errors: list[ServiceTestResultError] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.service_test_result_error import ServiceTestResultError # noqa: PLC0415
        from ..models.service_test_result_measure import ServiceTestResultMeasure # noqa: PLC0415
        type_ = self.type_

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        result: str | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result


        test_measure: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.test_measure, Unset):
            test_measure = []
            for test_measure_item_data in self.test_measure:
                test_measure_item = test_measure_item_data.to_dict()
                test_measure.append(test_measure_item)



        errors: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.errors, Unset):
            errors = []
            for errors_item_data in self.errors:
                errors_item = errors_item_data.to_dict()
                errors.append(errors_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if type_ is not UNSET:
            field_dict["type"] = type_
        if status is not UNSET:
            field_dict["status"] = status
        if result is not UNSET:
            field_dict["result"] = result
        if test_measure is not UNSET:
            field_dict["testMeasure"] = test_measure
        if errors is not UNSET:
            field_dict["errors"] = errors

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_test_result_error import ServiceTestResultError # noqa: PLC0415
        from ..models.service_test_result_measure import ServiceTestResultMeasure # noqa: PLC0415
        d = dict(src_dict)
        type_ = d.pop("type", UNSET)

        _status = d.pop("status", UNSET)
        status: ServiceTestResultsStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_service_test_results_status(_status)




        _result = d.pop("result", UNSET)
        result: ServiceTestResultsResult | Unset
        if isinstance(_result,  Unset):
            result = UNSET
        else:
            result = check_service_test_results_result(_result)




        _test_measure = d.pop("testMeasure", UNSET)
        test_measure: list[ServiceTestResultMeasure] | Unset = UNSET
        if _test_measure is not UNSET:
            test_measure = []
            for test_measure_item_data in _test_measure:
                test_measure_item = ServiceTestResultMeasure.from_dict(test_measure_item_data)



                test_measure.append(test_measure_item)


        _errors = d.pop("errors", UNSET)
        errors: list[ServiceTestResultError] | Unset = UNSET
        if _errors is not UNSET:
            errors = []
            for errors_item_data in _errors:
                errors_item = ServiceTestResultError.from_dict(errors_item_data)



                errors.append(errors_item)


        service_test_results = cls(
            type_=type_,
            status=status,
            result=result,
            test_measure=test_measure,
            errors=errors,
        )


        service_test_results.additional_properties = d
        return service_test_results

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
