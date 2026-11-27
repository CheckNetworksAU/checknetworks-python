from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.get_data_service_diagnostic_types_response_200_results_item_inputs_item import GetDataServiceDiagnosticTypesResponse200ResultsItemInputsItem





T = TypeVar("T", bound="GetDataServiceDiagnosticTypesResponse200ResultsItem")



@_attrs_define
class GetDataServiceDiagnosticTypesResponse200ResultsItem:
    """ 
        Attributes:
            code (str):  Example: LINE_QUALITY_DIAGNOSTIC.
            name (str):  Example: Line Quality Diagnostic.
            description (str):
            escalate_if (str): When to raise a fault ticket instead of running the test again.
            inputs (list[GetDataServiceDiagnosticTypesResponse200ResultsItemInputsItem]):
     """

    code: str
    name: str
    description: str
    escalate_if: str
    inputs: list[GetDataServiceDiagnosticTypesResponse200ResultsItemInputsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_data_service_diagnostic_types_response_200_results_item_inputs_item import GetDataServiceDiagnosticTypesResponse200ResultsItemInputsItem # noqa: PLC0415
        code = self.code

        name = self.name

        description = self.description

        escalate_if = self.escalate_if

        inputs = []
        for inputs_item_data in self.inputs:
            inputs_item = inputs_item_data.to_dict()
            inputs.append(inputs_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "code": code,
            "name": name,
            "description": description,
            "escalateIf": escalate_if,
            "inputs": inputs,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_data_service_diagnostic_types_response_200_results_item_inputs_item import GetDataServiceDiagnosticTypesResponse200ResultsItemInputsItem # noqa: PLC0415
        d = dict(src_dict)
        code = d.pop("code")

        name = d.pop("name")

        description = d.pop("description")

        escalate_if = d.pop("escalateIf")

        inputs = []
        _inputs = d.pop("inputs")
        for inputs_item_data in (_inputs):
            inputs_item = GetDataServiceDiagnosticTypesResponse200ResultsItemInputsItem.from_dict(inputs_item_data)



            inputs.append(inputs_item)


        get_data_service_diagnostic_types_response_200_results_item = cls(
            code=code,
            name=name,
            description=description,
            escalate_if=escalate_if,
            inputs=inputs,
        )


        get_data_service_diagnostic_types_response_200_results_item.additional_properties = d
        return get_data_service_diagnostic_types_response_200_results_item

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
