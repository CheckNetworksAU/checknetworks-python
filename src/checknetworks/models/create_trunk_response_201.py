from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.bundle_item import BundleItem
  from ..models.create_trunk_response_201_result_type_0 import CreateTrunkResponse201ResultType0





T = TypeVar("T", bound="CreateTrunkResponse201")



@_attrs_define
class CreateTrunkResponse201:
    """ 
        Attributes:
            result (BundleItem | CreateTrunkResponse201ResultType0 | Unset):
     """

    result: BundleItem | CreateTrunkResponse201ResultType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.bundle_item import BundleItem # noqa: PLC0415
        from ..models.create_trunk_response_201_result_type_0 import CreateTrunkResponse201ResultType0 # noqa: PLC0415
        result: dict[str, Any] | Unset
        if isinstance(self.result, Unset):
            result = UNSET
        elif isinstance(self.result, CreateTrunkResponse201ResultType0):
            result = self.result.to_dict()
        else:
            result = self.result.to_dict()



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if result is not UNSET:
            field_dict["result"] = result

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bundle_item import BundleItem # noqa: PLC0415
        from ..models.create_trunk_response_201_result_type_0 import CreateTrunkResponse201ResultType0 # noqa: PLC0415
        d = dict(src_dict)
        def _parse_result(data: object) -> BundleItem | CreateTrunkResponse201ResultType0 | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                result_type_0 = CreateTrunkResponse201ResultType0.from_dict(data)



                return result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            result_type_1 = BundleItem.from_dict(data)



            return result_type_1

        result = _parse_result(d.pop("result", UNSET))


        create_trunk_response_201 = cls(
            result=result,
        )


        create_trunk_response_201.additional_properties = d
        return create_trunk_response_201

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
