from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.receive_sandbox_test_fax_response_202_result_status import check_receive_sandbox_test_fax_response_202_result_status
from ..models.receive_sandbox_test_fax_response_202_result_status import ReceiveSandboxTestFaxResponse202ResultStatus
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ReceiveSandboxTestFaxResponse202Result")



@_attrs_define
class ReceiveSandboxTestFaxResponse202Result:
    """ 
        Attributes:
            fax_id (UUID): The fax's id once it arrives, for `GET /fax/documents/{id}`.
            number (str): Your number the fax arrives on. Example: 61755501234.
            remote_number (str): The number the test fax comes from. Example: 61255500199.
            status (ReceiveSandboxTestFaxResponse202ResultStatus):
     """

    fax_id: UUID
    number: str
    remote_number: str
    status: ReceiveSandboxTestFaxResponse202ResultStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        fax_id = str(self.fax_id)

        number = self.number

        remote_number = self.remote_number

        status: str = self.status


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "faxId": fax_id,
            "number": number,
            "remoteNumber": remote_number,
            "status": status,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        fax_id = UUID(d.pop("faxId"))




        number = d.pop("number")

        remote_number = d.pop("remoteNumber")

        status = check_receive_sandbox_test_fax_response_202_result_status(d.pop("status"))




        receive_sandbox_test_fax_response_202_result = cls(
            fax_id=fax_id,
            number=number,
            remote_number=remote_number,
            status=status,
        )


        receive_sandbox_test_fax_response_202_result.additional_properties = d
        return receive_sandbox_test_fax_response_202_result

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
