from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.opticomm_diagnostic_test_status import check_opticomm_diagnostic_test_status
from ..models.opticomm_diagnostic_test_status import OpticommDiagnosticTestStatus
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.opticomm_service_test import OpticommServiceTest





T = TypeVar("T", bound="OpticommDiagnosticTest")



@_attrs_define
class OpticommDiagnosticTest:
    """ One diagnostic test. It wraps the carrier's own `ServiceTest` document with our tracking fields. Upstream has no API
    to read results, because results arrive only by callback. So this read is our extension. `serviceTest` is absent
    until the first callback lands.

        Attributes:
            id (str | Unset): The carrier test reference (OTR #). Example: OTR000000001812.
            external_id (str | Unset): Your reference for the test, when supplied on create. Example: PO-2026-04821.
            status (OpticommDiagnosticTestStatus | Unset):
            requested_at (datetime.datetime | Unset):
            completed_at (datetime.datetime | Unset):
            service_test (OpticommServiceTest | Unset): The carrier's own npis-diagnostics `ServiceTest` document, from the
                latest test callback. An integration built against Opticomm reads it unchanged. `serviceTestResults` arrives
                exactly as the carrier sends it. While the test is in progress, it is a list of `{type, status}` entries. On
                completion, it is an object keyed `"0"` with sibling flat `result` and `error` values. Their per-test payloads
                are the documented OTD/OUI/Session/Authentication/MAC-trace shapes.
     """

    id: str | Unset = UNSET
    external_id: str | Unset = UNSET
    status: OpticommDiagnosticTestStatus | Unset = UNSET
    requested_at: datetime.datetime | Unset = UNSET
    completed_at: datetime.datetime | Unset = UNSET
    service_test: OpticommServiceTest | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.opticomm_service_test import OpticommServiceTest # noqa: PLC0415
        id = self.id

        external_id = self.external_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        requested_at: str | Unset = UNSET
        if not isinstance(self.requested_at, Unset):
            requested_at = self.requested_at.isoformat()

        completed_at: str | Unset = UNSET
        if not isinstance(self.completed_at, Unset):
            completed_at = self.completed_at.isoformat()

        service_test: dict[str, Any] | Unset = UNSET
        if not isinstance(self.service_test, Unset):
            service_test = self.service_test.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if external_id is not UNSET:
            field_dict["externalId"] = external_id
        if status is not UNSET:
            field_dict["status"] = status
        if requested_at is not UNSET:
            field_dict["requestedAt"] = requested_at
        if completed_at is not UNSET:
            field_dict["completedAt"] = completed_at
        if service_test is not UNSET:
            field_dict["serviceTest"] = service_test

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.opticomm_service_test import OpticommServiceTest # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        external_id = d.pop("externalId", UNSET)

        _status = d.pop("status", UNSET)
        status: OpticommDiagnosticTestStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_opticomm_diagnostic_test_status(_status)




        _requested_at = d.pop("requestedAt", UNSET)
        requested_at: datetime.datetime | Unset
        if isinstance(_requested_at,  Unset):
            requested_at = UNSET
        else:
            requested_at = datetime.datetime.fromisoformat(_requested_at)




        _completed_at = d.pop("completedAt", UNSET)
        completed_at: datetime.datetime | Unset
        if isinstance(_completed_at,  Unset):
            completed_at = UNSET
        else:
            completed_at = datetime.datetime.fromisoformat(_completed_at)




        _service_test = d.pop("serviceTest", UNSET)
        service_test: OpticommServiceTest | Unset
        if isinstance(_service_test,  Unset):
            service_test = UNSET
        else:
            service_test = OpticommServiceTest.from_dict(_service_test)




        opticomm_diagnostic_test = cls(
            id=id,
            external_id=external_id,
            status=status,
            requested_at=requested_at,
            completed_at=completed_at,
            service_test=service_test,
        )


        opticomm_diagnostic_test.additional_properties = d
        return opticomm_diagnostic_test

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
