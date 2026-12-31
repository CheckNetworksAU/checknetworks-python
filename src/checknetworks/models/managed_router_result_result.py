from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.managed_router import ManagedRouter





T = TypeVar("T", bound="ManagedRouterResultResult")



@_attrs_define
class ManagedRouterResultResult:
    """ 
        Attributes:
            service_id (str):  Example: PRI000123456789.
            router (ManagedRouter): The end user's router on a data service, managed by us. The passwords are read with `GET
                /data/services/{ref}/router/passwords`.
     """

    service_id: str
    router: ManagedRouter
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.managed_router import ManagedRouter # noqa: PLC0415
        service_id = self.service_id

        router = self.router.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceId": service_id,
            "router": router,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.managed_router import ManagedRouter # noqa: PLC0415
        d = dict(src_dict)
        service_id = d.pop("serviceId")

        router = ManagedRouter.from_dict(d.pop("router"))




        managed_router_result_result = cls(
            service_id=service_id,
            router=router,
        )


        managed_router_result_result.additional_properties = d
        return managed_router_result_result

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
