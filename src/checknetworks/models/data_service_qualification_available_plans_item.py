from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="DataServiceQualificationAvailablePlansItem")



@_attrs_define
class DataServiceQualificationAvailablePlansItem:
    """ 
        Attributes:
            sku (str): The plan's SKU. Send it as `bandwidthProductSku` on an order. Example: NBN-BW-TC4-L2-100_20-FTP.
            name (str):  Example: 100/20 Mbps.
            download_mbps (int | None): The plan's advertised download speed in Mbps, from the product it sells as. Null
                when `productSku` is null. Example: 100.
            upload_mbps (int | None): The plan's advertised upload speed in Mbps, from the product it sells as. Null when
                `productSku` is null. Example: 20.
            product_sku (None | str): The product the plan sells as. Your price for it is the row with this `productSku` on
                `GET /account/pricing`. Null for a plan we have not yet linked to a product. Example: NBN_ONNET_RES_HOME_FAST.
     """

    sku: str
    name: str
    download_mbps: int | None
    upload_mbps: int | None
    product_sku: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        sku = self.sku

        name = self.name

        download_mbps: int | None
        download_mbps = self.download_mbps

        upload_mbps: int | None
        upload_mbps = self.upload_mbps

        product_sku: None | str
        product_sku = self.product_sku


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "sku": sku,
            "name": name,
            "downloadMbps": download_mbps,
            "uploadMbps": upload_mbps,
            "productSku": product_sku,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        sku = d.pop("sku")

        name = d.pop("name")

        def _parse_download_mbps(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        download_mbps = _parse_download_mbps(d.pop("downloadMbps"))


        def _parse_upload_mbps(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        upload_mbps = _parse_upload_mbps(d.pop("uploadMbps"))


        def _parse_product_sku(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        product_sku = _parse_product_sku(d.pop("productSku"))


        data_service_qualification_available_plans_item = cls(
            sku=sku,
            name=name,
            download_mbps=download_mbps,
            upload_mbps=upload_mbps,
            product_sku=product_sku,
        )


        data_service_qualification_available_plans_item.additional_properties = d
        return data_service_qualification_available_plans_item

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
