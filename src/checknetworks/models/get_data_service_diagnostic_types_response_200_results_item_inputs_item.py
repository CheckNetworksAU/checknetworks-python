from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_data_service_diagnostic_types_response_200_results_item_inputs_item_type import check_get_data_service_diagnostic_types_response_200_results_item_inputs_item_type
from ..models.get_data_service_diagnostic_types_response_200_results_item_inputs_item_type import GetDataServiceDiagnosticTypesResponse200ResultsItemInputsItemType
from typing import cast






T = TypeVar("T", bound="GetDataServiceDiagnosticTypesResponse200ResultsItemInputsItem")



@_attrs_define
class GetDataServiceDiagnosticTypesResponse200ResultsItemInputsItem:
    """ 
        Attributes:
            name (str): The key to send it under in `inputs`. Example: resync_type.
            label (str):
            type_ (GetDataServiceDiagnosticTypesResponse200ResultsItemInputsItemType):
            required (bool):
            default (None | str): Used when you leave the input out.
            options (list[str] | None): For an `enum` input, the values it takes.
            help_ (None | str):
     """

    name: str
    label: str
    type_: GetDataServiceDiagnosticTypesResponse200ResultsItemInputsItemType
    required: bool
    default: None | str
    options: list[str] | None
    help_: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        label = self.label

        type_: str = self.type_

        required = self.required

        default: None | str
        default = self.default

        options: list[str] | None
        if isinstance(self.options, list):
            options = self.options


        else:
            options = self.options

        help_: None | str
        help_ = self.help_


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "label": label,
            "type": type_,
            "required": required,
            "default": default,
            "options": options,
            "help": help_,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        label = d.pop("label")

        type_ = check_get_data_service_diagnostic_types_response_200_results_item_inputs_item_type(d.pop("type"))




        required = d.pop("required")

        def _parse_default(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        default = _parse_default(d.pop("default"))


        def _parse_options(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                options_type_0 = cast(list[str], data)

                return options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        options = _parse_options(d.pop("options"))


        def _parse_help_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        help_ = _parse_help_(d.pop("help"))


        get_data_service_diagnostic_types_response_200_results_item_inputs_item = cls(
            name=name,
            label=label,
            type_=type_,
            required=required,
            default=default,
            options=options,
            help_=help_,
        )


        get_data_service_diagnostic_types_response_200_results_item_inputs_item.additional_properties = d
        return get_data_service_diagnostic_types_response_200_results_item_inputs_item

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
