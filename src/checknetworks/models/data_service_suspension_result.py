from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.data_service_suspension_result_result import DataServiceSuspensionResultResult





T = TypeVar("T", bound="DataServiceSuspensionResult")



@_attrs_define
class DataServiceSuspensionResult:
    """ The service after a suspend or a resume.

        Attributes:
            result (DataServiceSuspensionResultResult):
     """

    result: DataServiceSuspensionResultResult
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.data_service_suspension_result_result import DataServiceSuspensionResultResult # noqa: PLC0415
        result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_service_suspension_result_result import DataServiceSuspensionResultResult # noqa: PLC0415
        d = dict(src_dict)
        result = DataServiceSuspensionResultResult.from_dict(d.pop("result"))




        data_service_suspension_result = cls(
            result=result,
        )


        data_service_suspension_result.additional_properties = d
        return data_service_suspension_result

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
