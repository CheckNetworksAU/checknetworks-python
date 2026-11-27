from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_diagnostic_test_result import check_data_diagnostic_test_result
from ..models.data_diagnostic_test_result import DataDiagnosticTestResult
from ..models.data_diagnostic_test_status import check_data_diagnostic_test_status
from ..models.data_diagnostic_test_status import DataDiagnosticTestStatus
from typing import cast
import datetime






T = TypeVar("T", bound="DataDiagnosticTest")



@_attrs_define
class DataDiagnosticTest:
    """ 
        Attributes:
            id (str): The test's id, the carrier's reference for it. Example: WRI000000004846.
            href (str):
            service (str): The service's product reference. Example: PRI000123456789.
            test (str): The test's code, as `GET /data/services/{ref}/diagnostics/types` lists it. Example: NTD_STATUS.
            name (str):  Example: NTD Status.
            status (DataDiagnosticTestStatus): Where the test is, taken from either carrier's own states. `accepted` means
                it was asked for and has not started. `in_progress` and `completed` are what they say. `cancelled` also covers a
                test whose result never came. `rejected` means the carrier refused it.
            result (DataDiagnosticTestResult): `passed` or `failed` once the carrier says. `none` until then, or for a test
                with no pass or fail.
            requested_at (datetime.datetime | None):
            completed_at (datetime.datetime | None):
     """

    id: str
    href: str
    service: str
    test: str
    name: str
    status: DataDiagnosticTestStatus
    result: DataDiagnosticTestResult
    requested_at: datetime.datetime | None
    completed_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        href = self.href

        service = self.service

        test = self.test

        name = self.name

        status: str = self.status

        result: str = self.result

        requested_at: None | str
        if isinstance(self.requested_at, datetime.datetime):
            requested_at = self.requested_at.isoformat()
        else:
            requested_at = self.requested_at

        completed_at: None | str
        if isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "href": href,
            "service": service,
            "test": test,
            "name": name,
            "status": status,
            "result": result,
            "requestedAt": requested_at,
            "completedAt": completed_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        href = d.pop("href")

        service = d.pop("service")

        test = d.pop("test")

        name = d.pop("name")

        status = check_data_diagnostic_test_status(d.pop("status"))




        result = check_data_diagnostic_test_result(d.pop("result"))




        def _parse_requested_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                requested_at_type_0 = datetime.datetime.fromisoformat(data)



                return requested_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        requested_at = _parse_requested_at(d.pop("requestedAt"))


        def _parse_completed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)



                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        completed_at = _parse_completed_at(d.pop("completedAt"))


        data_diagnostic_test = cls(
            id=id,
            href=href,
            service=service,
            test=test,
            name=name,
            status=status,
            result=result,
            requested_at=requested_at,
            completed_at=completed_at,
        )


        data_diagnostic_test.additional_properties = d
        return data_diagnostic_test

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
