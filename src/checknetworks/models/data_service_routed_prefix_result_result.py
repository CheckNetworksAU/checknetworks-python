from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.data_service_routed_prefix import DataServiceRoutedPrefix





T = TypeVar("T", bound="DataServiceRoutedPrefixResultResult")



@_attrs_define
class DataServiceRoutedPrefixResultResult:
    """ 
        Attributes:
            service_id (str): The service's product reference. Example: PRI000123456789.
            routed_prefix (DataServiceRoutedPrefix): A routed IPv4 block on a data service, routed to its static IPv4
                address:
                a single address (`32`), or a `/30`, `/29`, `/28` or `/27`. A block that
                takes the service to 16 or more extra addresses waits for our approval
                (`pending`), and nothing is added or charged until we approve it.
     """

    service_id: str
    routed_prefix: DataServiceRoutedPrefix
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.data_service_routed_prefix import DataServiceRoutedPrefix # noqa: PLC0415
        service_id = self.service_id

        routed_prefix = self.routed_prefix.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceId": service_id,
            "routedPrefix": routed_prefix,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_service_routed_prefix import DataServiceRoutedPrefix # noqa: PLC0415
        d = dict(src_dict)
        service_id = d.pop("serviceId")

        routed_prefix = DataServiceRoutedPrefix.from_dict(d.pop("routedPrefix"))




        data_service_routed_prefix_result_result = cls(
            service_id=service_id,
            routed_prefix=routed_prefix,
        )


        data_service_routed_prefix_result_result.additional_properties = d
        return data_service_routed_prefix_result_result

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
