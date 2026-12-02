from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.complaints_process import ComplaintsProcess





T = TypeVar("T", bound="GetComplianceComplaintsProcessResponse200")



@_attrs_define
class GetComplianceComplaintsProcessResponse200:
    """ 
        Attributes:
            result (ComplaintsProcess): Your own complaints-handling process and network outage
                complaints-handling process, under the Consumer Complaints Handling
                Industry Standard 2018 (s8(1)(f), s10A, s10B). Your end-user portal shows
                yours once it is published, and is not open to your end users until it and
                your DFV statement are both published (`endUserAccess`). Approval by a
                named person and publishing both happen in the portal, at `portalUrl`.
     """

    result: ComplaintsProcess
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.complaints_process import ComplaintsProcess # noqa: PLC0415
        result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.complaints_process import ComplaintsProcess # noqa: PLC0415
        d = dict(src_dict)
        result = ComplaintsProcess.from_dict(d.pop("result"))




        get_compliance_complaints_process_response_200 = cls(
            result=result,
        )


        get_compliance_complaints_process_response_200.additional_properties = d
        return get_compliance_complaints_process_response_200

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
