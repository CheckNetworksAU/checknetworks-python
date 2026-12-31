from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="CreateDataTransferDisputeBody")



@_attrs_define
class CreateDataTransferDisputeBody:
    """ 
        Attributes:
            service_id (str): The service you lost, by its PRI, OPI, AVC or OAC. Example: PRI000000045092.
            reason (str): Why the transfer was not authorised. We pass it to the other provider. Example: The end user did
                not ask to move and has no account with another provider..
     """

    service_id: str
    reason: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        service_id = self.service_id

        reason = self.reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceId": service_id,
            "reason": reason,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        service_id = d.pop("serviceId")

        reason = d.pop("reason")

        create_data_transfer_dispute_body = cls(
            service_id=service_id,
            reason=reason,
        )


        create_data_transfer_dispute_body.additional_properties = d
        return create_data_transfer_dispute_body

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
