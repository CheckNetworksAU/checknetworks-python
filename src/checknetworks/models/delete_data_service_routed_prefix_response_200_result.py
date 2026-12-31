from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from uuid import UUID






T = TypeVar("T", bound="DeleteDataServiceRoutedPrefixResponse200Result")



@_attrs_define
class DeleteDataServiceRoutedPrefixResponse200Result:
    """ 
        Attributes:
            service_id (str): The service's product reference. Example: PRI000123456789.
            id (UUID): The block's id. Example: 3f6c1a52-8d0e-4b8f-9a77-0f1f6e2d9c41.
            removed (bool): Whether there was a block to remove or a request to withdraw.
     """

    service_id: str
    id: UUID
    removed: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        service_id = self.service_id

        id = str(self.id)

        removed = self.removed


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceId": service_id,
            "id": id,
            "removed": removed,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        service_id = d.pop("serviceId")

        id = UUID(d.pop("id"))




        removed = d.pop("removed")

        delete_data_service_routed_prefix_response_200_result = cls(
            service_id=service_id,
            id=id,
            removed=removed,
        )


        delete_data_service_routed_prefix_response_200_result.additional_properties = d
        return delete_data_service_routed_prefix_response_200_result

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
