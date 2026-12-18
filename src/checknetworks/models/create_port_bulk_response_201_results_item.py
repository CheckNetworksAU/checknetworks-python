from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.port_order import PortOrder





T = TypeVar("T", bound="CreatePortBulkResponse201ResultsItem")



@_attrs_define
class CreatePortBulkResponse201ResultsItem:
    """ 
        Attributes:
            port (PortOrder): A number port, in or out, as the portal's port page shows it: its state, who it is waiting on,
                its history step by step, the cutover and why it stopped. Named by `reference`. Times are ISO 8601 with an
                offset; dates are on your account's calendar.
            verification_code_sent (bool): Whether this port's verification code went to its number. False: send one with
                `POST /ports/{reference}/verification-code`.
     """

    port: PortOrder
    verification_code_sent: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.port_order import PortOrder # noqa: PLC0415
        port = self.port.to_dict()

        verification_code_sent = self.verification_code_sent


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "port": port,
            "verificationCodeSent": verification_code_sent,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.port_order import PortOrder # noqa: PLC0415
        d = dict(src_dict)
        port = PortOrder.from_dict(d.pop("port"))




        verification_code_sent = d.pop("verificationCodeSent")

        create_port_bulk_response_201_results_item = cls(
            port=port,
            verification_code_sent=verification_code_sent,
        )


        create_port_bulk_response_201_results_item.additional_properties = d
        return create_port_bulk_response_201_results_item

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
