from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.step_delegation import StepDelegation





T = TypeVar("T", bound="CreateDataOrderDelegationResponse201")



@_attrs_define
class CreateDataOrderDelegationResponse201:
    """ 
        Attributes:
            result (StepDelegation): One step of a port or a data order handed to a named person by a one-use emailed link.
                The link and the email code are never returned: only the person they were sent to can use them.
     """

    result: StepDelegation
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.step_delegation import StepDelegation # noqa: PLC0415
        result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.step_delegation import StepDelegation # noqa: PLC0415
        d = dict(src_dict)
        result = StepDelegation.from_dict(d.pop("result"))




        create_data_order_delegation_response_201 = cls(
            result=result,
        )


        create_data_order_delegation_response_201.additional_properties = d
        return create_data_order_delegation_response_201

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
