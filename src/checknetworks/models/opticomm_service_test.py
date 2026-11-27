from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.opticomm_service_test_execution_date import OpticommServiceTestExecutionDate
  from ..models.opticomm_service_test_service_ref import OpticommServiceTestServiceRef
  from ..models.opticomm_service_test_test_specification_ref import OpticommServiceTestTestSpecificationRef





T = TypeVar("T", bound="OpticommServiceTest")



@_attrs_define
class OpticommServiceTest:
    """ The carrier's own npis-diagnostics `ServiceTest` document, from the latest test callback. An integration built
    against Opticomm reads it unchanged. `serviceTestResults` arrives exactly as the carrier sends it. While the test is
    in progress, it is a list of `{type, status}` entries. On completion, it is an object keyed `"0"` with sibling flat
    `result` and `error` values. Their per-test payloads are the documented OTD/OUI/Session/Authentication/MAC-trace
    shapes.

        Attributes:
            service_ref (OpticommServiceTestServiceRef | Unset):
            test_specification_ref (OpticommServiceTestTestSpecificationRef | Unset):
            execution_date (OpticommServiceTestExecutionDate | Unset):
            service_test_results (Any | Unset): The carrier's results tree, verbatim (shape varies by state and test).
     """

    service_ref: OpticommServiceTestServiceRef | Unset = UNSET
    test_specification_ref: OpticommServiceTestTestSpecificationRef | Unset = UNSET
    execution_date: OpticommServiceTestExecutionDate | Unset = UNSET
    service_test_results: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.opticomm_service_test_execution_date import OpticommServiceTestExecutionDate # noqa: PLC0415
        from ..models.opticomm_service_test_service_ref import OpticommServiceTestServiceRef # noqa: PLC0415
        from ..models.opticomm_service_test_test_specification_ref import OpticommServiceTestTestSpecificationRef # noqa: PLC0415
        service_ref: dict[str, Any] | Unset = UNSET
        if not isinstance(self.service_ref, Unset):
            service_ref = self.service_ref.to_dict()

        test_specification_ref: dict[str, Any] | Unset = UNSET
        if not isinstance(self.test_specification_ref, Unset):
            test_specification_ref = self.test_specification_ref.to_dict()

        execution_date: dict[str, Any] | Unset = UNSET
        if not isinstance(self.execution_date, Unset):
            execution_date = self.execution_date.to_dict()

        service_test_results = self.service_test_results


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if service_ref is not UNSET:
            field_dict["serviceRef"] = service_ref
        if test_specification_ref is not UNSET:
            field_dict["testSpecificationRef"] = test_specification_ref
        if execution_date is not UNSET:
            field_dict["executionDate"] = execution_date
        if service_test_results is not UNSET:
            field_dict["serviceTestResults"] = service_test_results

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.opticomm_service_test_execution_date import OpticommServiceTestExecutionDate # noqa: PLC0415
        from ..models.opticomm_service_test_service_ref import OpticommServiceTestServiceRef # noqa: PLC0415
        from ..models.opticomm_service_test_test_specification_ref import OpticommServiceTestTestSpecificationRef # noqa: PLC0415
        d = dict(src_dict)
        _service_ref = d.pop("serviceRef", UNSET)
        service_ref: OpticommServiceTestServiceRef | Unset
        if isinstance(_service_ref,  Unset):
            service_ref = UNSET
        else:
            service_ref = OpticommServiceTestServiceRef.from_dict(_service_ref)




        _test_specification_ref = d.pop("testSpecificationRef", UNSET)
        test_specification_ref: OpticommServiceTestTestSpecificationRef | Unset
        if isinstance(_test_specification_ref,  Unset):
            test_specification_ref = UNSET
        else:
            test_specification_ref = OpticommServiceTestTestSpecificationRef.from_dict(_test_specification_ref)




        _execution_date = d.pop("executionDate", UNSET)
        execution_date: OpticommServiceTestExecutionDate | Unset
        if isinstance(_execution_date,  Unset):
            execution_date = UNSET
        else:
            execution_date = OpticommServiceTestExecutionDate.from_dict(_execution_date)




        service_test_results = d.pop("serviceTestResults", UNSET)

        opticomm_service_test = cls(
            service_ref=service_ref,
            test_specification_ref=test_specification_ref,
            execution_date=execution_date,
            service_test_results=service_test_results,
        )


        opticomm_service_test.additional_properties = d
        return opticomm_service_test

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
