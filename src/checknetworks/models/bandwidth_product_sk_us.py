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
  from ..models.bandwidth_product_sku import BandwidthProductSKU





T = TypeVar("T", bound="BandwidthProductSKUs")



@_attrs_define
class BandwidthProductSKUs:
    """ 
        Attributes:
            query_date_time (datetime.datetime | Unset): When this query was run
            action (str | Unset): The action taken by this query
            location_ref (str | Unset): The Address LOC # used for the query
            service_type (str | Unset): The Service Type used for the query
            cpi_ref (str | Unset): The Copper Line CPI # used for the query
            count (int | Unset): The number of returned items
            bandwidth_product_sk_us (list[BandwidthProductSKU] | Unset):
     """

    query_date_time: datetime.datetime | Unset = UNSET
    action: str | Unset = UNSET
    location_ref: str | Unset = UNSET
    service_type: str | Unset = UNSET
    cpi_ref: str | Unset = UNSET
    count: int | Unset = UNSET
    bandwidth_product_sk_us: list[BandwidthProductSKU] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.bandwidth_product_sku import BandwidthProductSKU # noqa: PLC0415
        query_date_time: str | Unset = UNSET
        if not isinstance(self.query_date_time, Unset):
            query_date_time = self.query_date_time.isoformat()

        action = self.action

        location_ref = self.location_ref

        service_type = self.service_type

        cpi_ref = self.cpi_ref

        count = self.count

        bandwidth_product_sk_us: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.bandwidth_product_sk_us, Unset):
            bandwidth_product_sk_us = []
            for bandwidth_product_sk_us_item_data in self.bandwidth_product_sk_us:
                bandwidth_product_sk_us_item = bandwidth_product_sk_us_item_data.to_dict()
                bandwidth_product_sk_us.append(bandwidth_product_sk_us_item)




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
        if service_type is not UNSET:
            field_dict["serviceType"] = service_type
        if cpi_ref is not UNSET:
            field_dict["cpiRef"] = cpi_ref
        if count is not UNSET:
            field_dict["count"] = count
        if bandwidth_product_sk_us is not UNSET:
            field_dict["bandwidthProductSKUs"] = bandwidth_product_sk_us

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bandwidth_product_sku import BandwidthProductSKU # noqa: PLC0415
        d = dict(src_dict)
        _query_date_time = d.pop("queryDateTime", UNSET)
        query_date_time: datetime.datetime | Unset
        if isinstance(_query_date_time,  Unset):
            query_date_time = UNSET
        else:
            query_date_time = datetime.datetime.fromisoformat(_query_date_time)




        action = d.pop("action", UNSET)

        location_ref = d.pop("locationRef", UNSET)

        service_type = d.pop("serviceType", UNSET)

        cpi_ref = d.pop("cpiRef", UNSET)

        count = d.pop("count", UNSET)

        _bandwidth_product_sk_us = d.pop("bandwidthProductSKUs", UNSET)
        bandwidth_product_sk_us: list[BandwidthProductSKU] | Unset = UNSET
        if _bandwidth_product_sk_us is not UNSET:
            bandwidth_product_sk_us = []
            for bandwidth_product_sk_us_item_data in _bandwidth_product_sk_us:
                bandwidth_product_sk_us_item = BandwidthProductSKU.from_dict(bandwidth_product_sk_us_item_data)



                bandwidth_product_sk_us.append(bandwidth_product_sk_us_item)


        bandwidth_product_sk_us = cls(
            query_date_time=query_date_time,
            action=action,
            location_ref=location_ref,
            service_type=service_type,
            cpi_ref=cpi_ref,
            count=count,
            bandwidth_product_sk_us=bandwidth_product_sk_us,
        )


        bandwidth_product_sk_us.additional_properties = d
        return bandwidth_product_sk_us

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
