from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.test_psa_connection_response_200_result_status import check_test_psa_connection_response_200_result_status
from ..models.test_psa_connection_response_200_result_status import TestPsaConnectionResponse200ResultStatus
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="TestPsaConnectionResponse200Result")



@_attrs_define
class TestPsaConnectionResponse200Result:
    """ 
        Attributes:
            status (TestPsaConnectionResponse200ResultStatus | Unset):
            last_error (None | str | Unset):
     """

    status: TestPsaConnectionResponse200ResultStatus | Unset = UNSET
    last_error: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        last_error: None | str | Unset
        if isinstance(self.last_error, Unset):
            last_error = UNSET
        else:
            last_error = self.last_error


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if status is not UNSET:
            field_dict["status"] = status
        if last_error is not UNSET:
            field_dict["lastError"] = last_error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _status = d.pop("status", UNSET)
        status: TestPsaConnectionResponse200ResultStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_test_psa_connection_response_200_result_status(_status)




        def _parse_last_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_error = _parse_last_error(d.pop("lastError", UNSET))


        test_psa_connection_response_200_result = cls(
            status=status,
            last_error=last_error,
        )


        test_psa_connection_response_200_result.additional_properties = d
        return test_psa_connection_response_200_result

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
