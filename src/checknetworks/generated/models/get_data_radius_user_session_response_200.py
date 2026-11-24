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
  from ..models.data_radius_session import DataRadiusSession





T = TypeVar("T", bound="GetDataRadiusUserSessionResponse200")



@_attrs_define
class GetDataRadiusUserSessionResponse200:
    """ 
        Attributes:
            result (DataRadiusNotChecked | DataRadiusNotOnOurRadius | DataRadiusSession | None):
     """

    result: DataRadiusNotChecked | DataRadiusNotOnOurRadius | DataRadiusSession | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.data_radius_not_checked import DataRadiusNotChecked # noqa: PLC0415
        from ..models.data_radius_not_on_our_radius import DataRadiusNotOnOurRadius # noqa: PLC0415
        from ..models.data_radius_session import DataRadiusSession # noqa: PLC0415
        result: dict[str, Any] | None
        if isinstance(self.result, DataRadiusSession):
            result = self.result.to_dict()
        elif isinstance(self.result, DataRadiusNotChecked):
            result = self.result.to_dict()
        elif isinstance(self.result, DataRadiusNotOnOurRadius):
            result = self.result.to_dict()
        else:
            result = self.result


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
        from ..models.data_radius_session import DataRadiusSession # noqa: PLC0415
        d = dict(src_dict)
        def _parse_result(data: object) -> DataRadiusNotChecked | DataRadiusNotOnOurRadius | DataRadiusSession | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                result_type_0 = DataRadiusSession.from_dict(data)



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
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                result_type_2 = DataRadiusNotOnOurRadius.from_dict(data)



                return result_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataRadiusNotChecked | DataRadiusNotOnOurRadius | DataRadiusSession | None, data)

        result = _parse_result(d.pop("result"))


        get_data_radius_user_session_response_200 = cls(
            result=result,
        )


        get_data_radius_user_session_response_200.additional_properties = d
        return get_data_radius_user_session_response_200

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
