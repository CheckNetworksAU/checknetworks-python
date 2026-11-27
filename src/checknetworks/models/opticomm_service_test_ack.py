from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="OpticommServiceTestAck")



@_attrs_define
class OpticommServiceTestAck:
    """ The carrier-style acknowledgement for a requested test. Progress and results arrive asynchronously — poll the test
    at /opticomm/diagnostics/{testRef}.

        Attributes:
            id (str | Unset): The carrier test reference (OTR #). Example: OTR000000001812.
            status (str | Unset):  Example: Acknowledged.
            external_id (str | Unset): Your reference, echoed when supplied.
     """

    id: str | Unset = UNSET
    status: str | Unset = UNSET
    external_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status = self.status

        external_id = self.external_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if status is not UNSET:
            field_dict["status"] = status
        if external_id is not UNSET:
            field_dict["externalId"] = external_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        status = d.pop("status", UNSET)

        external_id = d.pop("externalId", UNSET)

        opticomm_service_test_ack = cls(
            id=id,
            status=status,
            external_id=external_id,
        )


        opticomm_service_test_ack.additional_properties = d
        return opticomm_service_test_ack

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
