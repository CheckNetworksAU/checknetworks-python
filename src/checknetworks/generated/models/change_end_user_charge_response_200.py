from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.end_user_charge import EndUserCharge





T = TypeVar("T", bound="ChangeEndUserChargeResponse200")



@_attrs_define
class ChangeEndUserChargeResponse200:
    """ 
        Attributes:
            result (EndUserCharge | Unset): One of your own charges on an end user's bill. The amount is ex-GST;
                GST is added on the invoice.
     """

    result: EndUserCharge | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_charge import EndUserCharge # noqa: PLC0415
        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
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
        from ..models.end_user_charge import EndUserCharge # noqa: PLC0415
        d = dict(src_dict)
        _result = d.pop("result", UNSET)
        result: EndUserCharge | Unset
        if isinstance(_result,  Unset):
            result = UNSET
        else:
            result = EndUserCharge.from_dict(_result)




        change_end_user_charge_response_200 = cls(
            result=result,
        )


        change_end_user_charge_response_200.additional_properties = d
        return change_end_user_charge_response_200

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
