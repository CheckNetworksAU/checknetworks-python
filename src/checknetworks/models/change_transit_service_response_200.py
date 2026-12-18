from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.transit_change_quote import TransitChangeQuote
  from ..models.transit_service import TransitService





T = TypeVar("T", bound="ChangeTransitServiceResponse200")



@_attrs_define
class ChangeTransitServiceResponse200:
    """ 
        Attributes:
            result (TransitChangeQuote | TransitService):
     """

    result: TransitChangeQuote | TransitService
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.transit_change_quote import TransitChangeQuote # noqa: PLC0415
        from ..models.transit_service import TransitService # noqa: PLC0415
        result: dict[str, Any]
        if isinstance(self.result, TransitChangeQuote):
            result = self.result.to_dict()
        else:
            result = self.result.to_dict()



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.transit_change_quote import TransitChangeQuote # noqa: PLC0415
        from ..models.transit_service import TransitService # noqa: PLC0415
        d = dict(src_dict)
        def _parse_result(data: object) -> TransitChangeQuote | TransitService:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                result_type_0 = TransitChangeQuote.from_dict(data)



                return result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            result_type_1 = TransitService.from_dict(data)



            return result_type_1

        result = _parse_result(d.pop("result"))


        change_transit_service_response_200 = cls(
            result=result,
        )


        change_transit_service_response_200.additional_properties = d
        return change_transit_service_response_200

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
