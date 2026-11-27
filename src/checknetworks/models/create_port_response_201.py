from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.port_order import PortOrder





T = TypeVar("T", bound="CreatePortResponse201")



@_attrs_define
class CreatePortResponse201:
    """ 
        Attributes:
            result (PortOrder): A number port, in or out, as the portal's port page shows it: its state, who it is waiting
                on, its history step by step, the cutover and why it stopped. Named by `reference`. Times are ISO 8601 with an
                offset; dates are on your account's calendar.
            verification_code_sent (bool | None): On a mobile port, whether the verification code went to the number. Null
                on every other port.
     """

    result: PortOrder
    verification_code_sent: bool | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.port_order import PortOrder # noqa: PLC0415
        result = self.result.to_dict()

        verification_code_sent: bool | None
        verification_code_sent = self.verification_code_sent


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
            "verificationCodeSent": verification_code_sent,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.port_order import PortOrder # noqa: PLC0415
        d = dict(src_dict)
        result = PortOrder.from_dict(d.pop("result"))




        def _parse_verification_code_sent(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        verification_code_sent = _parse_verification_code_sent(d.pop("verificationCodeSent"))


        create_port_response_201 = cls(
            result=result,
            verification_code_sent=verification_code_sent,
        )


        create_port_response_201.additional_properties = d
        return create_port_response_201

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
