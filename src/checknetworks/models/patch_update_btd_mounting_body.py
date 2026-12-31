from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.patch_update_btd_mounting_body_mounting import check_patch_update_btd_mounting_body_mounting
from ..models.patch_update_btd_mounting_body_mounting import PatchUpdateBtdMountingBodyMounting
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="PatchUpdateBtdMountingBody")



@_attrs_define
class PatchUpdateBtdMountingBody:
    """ 
        Attributes:
            order_id (UUID): The Enterprise Ethernet order to update, by its id.
            mounting (PatchUpdateBtdMountingBodyMounting): The preferred way the BTD Device is to be mounted.
            device_version (str): The version of the BTD Device to be mounted. Example: BTD-2.1.
     """

    order_id: UUID
    mounting: PatchUpdateBtdMountingBodyMounting
    device_version: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        order_id = str(self.order_id)

        mounting: str = self.mounting

        device_version = self.device_version


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "orderId": order_id,
            "mounting": mounting,
            "deviceVersion": device_version,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        order_id = UUID(d.pop("orderId"))




        mounting = check_patch_update_btd_mounting_body_mounting(d.pop("mounting"))




        device_version = d.pop("deviceVersion")

        patch_update_btd_mounting_body = cls(
            order_id=order_id,
            mounting=mounting,
            device_version=device_version,
        )


        patch_update_btd_mounting_body.additional_properties = d
        return patch_update_btd_mounting_body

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
