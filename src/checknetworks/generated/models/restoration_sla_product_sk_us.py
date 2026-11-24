from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.restoration_sla_product import RestorationSLAProduct





T = TypeVar("T", bound="RestorationSLAProductSKUs")



@_attrs_define
class RestorationSLAProductSKUs:
    """ 
        Attributes:
            query_date_time (datetime.datetime | Unset): When this query was run
            action (str | Unset): The action taken by this query
            location_ref (str | Unset): The Address LOC # used for the query
            bandwidth_product_sku (str | Unset): The Bandwidth Product SKU used for the query
            count (int | Unset): The number of returned items
            restoration_sla_product_sk_us (list[RestorationSLAProduct] | Unset):
     """

    query_date_time: datetime.datetime | Unset = UNSET
    action: str | Unset = UNSET
    location_ref: str | Unset = UNSET
    bandwidth_product_sku: str | Unset = UNSET
    count: int | Unset = UNSET
    restoration_sla_product_sk_us: list[RestorationSLAProduct] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.restoration_sla_product import RestorationSLAProduct # noqa: PLC0415
        query_date_time: str | Unset = UNSET
        if not isinstance(self.query_date_time, Unset):
            query_date_time = self.query_date_time.isoformat()

        action = self.action

        location_ref = self.location_ref

        bandwidth_product_sku = self.bandwidth_product_sku

        count = self.count

        restoration_sla_product_sk_us: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.restoration_sla_product_sk_us, Unset):
            restoration_sla_product_sk_us = []
            for restoration_sla_product_sk_us_item_data in self.restoration_sla_product_sk_us:
                restoration_sla_product_sk_us_item = restoration_sla_product_sk_us_item_data.to_dict()
                restoration_sla_product_sk_us.append(restoration_sla_product_sk_us_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if query_date_time is not UNSET:
            field_dict["queryDateTime"] = query_date_time
        if action is not UNSET:
            field_dict["action"] = action
        if location_ref is not UNSET:
            field_dict["locationRef"] = location_ref
        if bandwidth_product_sku is not UNSET:
            field_dict["bandwidthProductSKU"] = bandwidth_product_sku
        if count is not UNSET:
            field_dict["count"] = count
        if restoration_sla_product_sk_us is not UNSET:
            field_dict["restorationSLAProductSKUs"] = restoration_sla_product_sk_us

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.restoration_sla_product import RestorationSLAProduct # noqa: PLC0415
        d = dict(src_dict)
        _query_date_time = d.pop("queryDateTime", UNSET)
        query_date_time: datetime.datetime | Unset
        if isinstance(_query_date_time,  Unset):
            query_date_time = UNSET
        else:
            query_date_time = datetime.datetime.fromisoformat(_query_date_time)




        action = d.pop("action", UNSET)

        location_ref = d.pop("locationRef", UNSET)

        bandwidth_product_sku = d.pop("bandwidthProductSKU", UNSET)

        count = d.pop("count", UNSET)

        _restoration_sla_product_sk_us = d.pop("restorationSLAProductSKUs", UNSET)
        restoration_sla_product_sk_us: list[RestorationSLAProduct] | Unset = UNSET
        if _restoration_sla_product_sk_us is not UNSET:
            restoration_sla_product_sk_us = []
            for restoration_sla_product_sk_us_item_data in _restoration_sla_product_sk_us:
                restoration_sla_product_sk_us_item = RestorationSLAProduct.from_dict(restoration_sla_product_sk_us_item_data)



                restoration_sla_product_sk_us.append(restoration_sla_product_sk_us_item)


        restoration_sla_product_sk_us = cls(
            query_date_time=query_date_time,
            action=action,
            location_ref=location_ref,
            bandwidth_product_sku=bandwidth_product_sku,
            count=count,
            restoration_sla_product_sk_us=restoration_sla_product_sk_us,
        )


        restoration_sla_product_sk_us.additional_properties = d
        return restoration_sla_product_sk_us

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
