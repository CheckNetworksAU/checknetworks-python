from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="DeleteDataServiceRoutedSubnetResponse200Result")



@_attrs_define
class DeleteDataServiceRoutedSubnetResponse200Result:
    """ 
        Attributes:
            id (str): The service's product reference. Example: PRI000123456789.
            routed_subnet (None | str): Always null once removed.
            removed (bool): Whether the service had a /29 to remove.
     """

    id: str
    routed_subnet: None | str
    removed: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        routed_subnet: None | str
        routed_subnet = self.routed_subnet

        removed = self.removed


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "routedSubnet": routed_subnet,
            "removed": removed,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        def _parse_routed_subnet(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        routed_subnet = _parse_routed_subnet(d.pop("routedSubnet"))


        removed = d.pop("removed")

        delete_data_service_routed_subnet_response_200_result = cls(
            id=id,
            routed_subnet=routed_subnet,
            removed=removed,
        )


        delete_data_service_routed_subnet_response_200_result.additional_properties = d
        return delete_data_service_routed_subnet_response_200_result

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
