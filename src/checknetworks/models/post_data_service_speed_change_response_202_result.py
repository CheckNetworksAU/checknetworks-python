from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_data_service_speed_change_response_202_result_status import check_post_data_service_speed_change_response_202_result_status
from ..models.post_data_service_speed_change_response_202_result_status import PostDataServiceSpeedChangeResponse202ResultStatus
from ..models.post_data_service_speed_change_response_202_result_type import check_post_data_service_speed_change_response_202_result_type
from ..models.post_data_service_speed_change_response_202_result_type import PostDataServiceSpeedChangeResponse202ResultType
from typing import cast






T = TypeVar("T", bound="PostDataServiceSpeedChangeResponse202Result")



@_attrs_define
class PostDataServiceSpeedChangeResponse202Result:
    """ 
        Attributes:
            order_id (None | str): The Modify order's id, on GET /data/orders/{id}.
            href (None | str): Link to the order on the Check Networks API.
            type_ (PostDataServiceSpeedChangeResponse202ResultType):
            status (PostDataServiceSpeedChangeResponse202ResultStatus):
            service (str): The service's product reference.
            bandwidth_product_sku (str):
     """

    order_id: None | str
    href: None | str
    type_: PostDataServiceSpeedChangeResponse202ResultType
    status: PostDataServiceSpeedChangeResponse202ResultStatus
    service: str
    bandwidth_product_sku: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        order_id: None | str
        order_id = self.order_id

        href: None | str
        href = self.href

        type_: str = self.type_

        status: str = self.status

        service = self.service

        bandwidth_product_sku = self.bandwidth_product_sku


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "orderId": order_id,
            "href": href,
            "type": type_,
            "status": status,
            "service": service,
            "bandwidthProductSku": bandwidth_product_sku,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_order_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        order_id = _parse_order_id(d.pop("orderId"))


        def _parse_href(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        href = _parse_href(d.pop("href"))


        type_ = check_post_data_service_speed_change_response_202_result_type(d.pop("type"))




        status = check_post_data_service_speed_change_response_202_result_status(d.pop("status"))




        service = d.pop("service")

        bandwidth_product_sku = d.pop("bandwidthProductSku")

        post_data_service_speed_change_response_202_result = cls(
            order_id=order_id,
            href=href,
            type_=type_,
            status=status,
            service=service,
            bandwidth_product_sku=bandwidth_product_sku,
        )


        post_data_service_speed_change_response_202_result.additional_properties = d
        return post_data_service_speed_change_response_202_result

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
