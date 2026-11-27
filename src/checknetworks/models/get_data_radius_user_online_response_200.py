from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.data_radius_not_checked import DataRadiusNotChecked
  from ..models.data_radius_not_on_our_radius import DataRadiusNotOnOurRadius
  from ..models.get_data_radius_user_online_response_200_result_type_0 import GetDataRadiusUserOnlineResponse200ResultType0





T = TypeVar("T", bound="GetDataRadiusUserOnlineResponse200")



@_attrs_define
class GetDataRadiusUserOnlineResponse200:
    """ 
        Attributes:
            result (DataRadiusNotChecked | DataRadiusNotOnOurRadius | GetDataRadiusUserOnlineResponse200ResultType0):
     """

    result: DataRadiusNotChecked | DataRadiusNotOnOurRadius | GetDataRadiusUserOnlineResponse200ResultType0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.data_radius_not_checked import DataRadiusNotChecked # noqa: PLC0415
        from ..models.data_radius_not_on_our_radius import DataRadiusNotOnOurRadius # noqa: PLC0415
        from ..models.get_data_radius_user_online_response_200_result_type_0 import GetDataRadiusUserOnlineResponse200ResultType0 # noqa: PLC0415
        result: dict[str, Any]
        if isinstance(self.result, GetDataRadiusUserOnlineResponse200ResultType0):
            result = self.result.to_dict()
        elif isinstance(self.result, DataRadiusNotChecked):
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
        from ..models.data_radius_not_checked import DataRadiusNotChecked # noqa: PLC0415
        from ..models.data_radius_not_on_our_radius import DataRadiusNotOnOurRadius # noqa: PLC0415
        from ..models.get_data_radius_user_online_response_200_result_type_0 import GetDataRadiusUserOnlineResponse200ResultType0 # noqa: PLC0415
        d = dict(src_dict)
        def _parse_result(data: object) -> DataRadiusNotChecked | DataRadiusNotOnOurRadius | GetDataRadiusUserOnlineResponse200ResultType0:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                result_type_0 = GetDataRadiusUserOnlineResponse200ResultType0.from_dict(data)



                return result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                result_type_1 = DataRadiusNotChecked.from_dict(data)



                return result_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            result_type_2 = DataRadiusNotOnOurRadius.from_dict(data)



            return result_type_2

        result = _parse_result(d.pop("result"))


        get_data_radius_user_online_response_200 = cls(
            result=result,
        )


        get_data_radius_user_online_response_200.additional_properties = d
        return get_data_radius_user_online_response_200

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
