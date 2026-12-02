from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="PostDataServiceSpeedChangeBody")



@_attrs_define
class PostDataServiceSpeedChangeBody:
    """ 
        Attributes:
            bandwidth_product_sku (str): The speed to change to, from GET /data/services/{ref}/speed-change. Example: NBN-
                BW-TC4-L2-100_40-FTP.
     """

    bandwidth_product_sku: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        bandwidth_product_sku = self.bandwidth_product_sku


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "bandwidthProductSku": bandwidth_product_sku,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bandwidth_product_sku = d.pop("bandwidthProductSku")

        post_data_service_speed_change_body = cls(
            bandwidth_product_sku=bandwidth_product_sku,
        )


        post_data_service_speed_change_body.additional_properties = d
        return post_data_service_speed_change_body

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
