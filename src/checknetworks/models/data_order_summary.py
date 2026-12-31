from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_order_summary_action_required_type_1 import check_data_order_summary_action_required_type_1
from ..models.data_order_summary_action_required_type_1 import DataOrderSummaryActionRequiredType1
from ..models.data_order_summary_action_required_type_2_type_1 import check_data_order_summary_action_required_type_2_type_1
from ..models.data_order_summary_action_required_type_2_type_1 import DataOrderSummaryActionRequiredType2Type1
from ..models.data_order_summary_action_required_type_3_type_1 import check_data_order_summary_action_required_type_3_type_1
from ..models.data_order_summary_action_required_type_3_type_1 import DataOrderSummaryActionRequiredType3Type1
from ..models.data_order_summary_network import check_data_order_summary_network
from ..models.data_order_summary_network import DataOrderSummaryNetwork
from ..models.data_order_summary_status import check_data_order_summary_status
from ..models.data_order_summary_status import DataOrderSummaryStatus
from ..models.data_order_summary_type import check_data_order_summary_type
from ..models.data_order_summary_type import DataOrderSummaryType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.data_service import DataService





T = TypeVar("T", bound="DataOrderSummary")



@_attrs_define
class DataOrderSummary:
    """ One order as a row of `GET /data/orders`. It has enough to act on without reading each order. Read the whole order
    at `GET /data/orders/{orderId}`, which is its `href`.

        Attributes:
            id (str): The order ID. This is the carrier's ID, or a Check Networks PND for an order the carrier does not have
                yet. The order read takes the same ID. Example: ORD010258996360.
            href (str): Link to the whole order.
            type_ (DataOrderSummaryType):
            status (DataOrderSummaryStatus): "InProgress" covers everything still moving, including an order waiting for
                you.
            status_reason (None | str): Why a failed order failed, or what an order waiting for you or for Check Networks
                needs. It is the same as on the order read.
            network (DataOrderSummaryNetwork):
            location_id (str): The premises the order is for, as a LOC or OPC id. Example: LOC000079427928.
            order_reference (None | str): Your own reference, as you sent it when you placed the order.
            service_id (None | str): The service the order produced, as an AVC or OVC id, once the carrier has assigned one.
            end_user (None | str): The end user the order is for, by its public number, or null. Example: 100042.
            end_user_name (None | str): That end user's name, or null. Example: Acme Pty Ltd.
            action_required (DataOrderSummaryActionRequiredType1 | DataOrderSummaryActionRequiredType2Type1 |
                DataOrderSummaryActionRequiredType3Type1 | None): What the order waits for from you, `provisioningRequired`,
                `appointmentRequired` or `ntdFull`, or null. The order read has the detail.
            tags (list[str]): Your own tags on the order.
            ordered_at (datetime.datetime): When the order was placed.
            updated_at (datetime.datetime | None): When the order last changed.
            sales_reference (None | str | Unset): The same value as `orderReference`, the order's sales reference.
            brand (None | Unset | UUID): The brand it belongs to, by its id from `GET /brands`. Null when it belongs to no
                brand. Example: 0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10.
            service (DataService | None | Unset): Present only with `expand=service`, the order's service in the shape of
                the service list, or null before there is one.
     """

    id: str
    href: str
    type_: DataOrderSummaryType
    status: DataOrderSummaryStatus
    status_reason: None | str
    network: DataOrderSummaryNetwork
    location_id: str
    order_reference: None | str
    service_id: None | str
    end_user: None | str
    end_user_name: None | str
    action_required: DataOrderSummaryActionRequiredType1 | DataOrderSummaryActionRequiredType2Type1 | DataOrderSummaryActionRequiredType3Type1 | None
    tags: list[str]
    ordered_at: datetime.datetime
    updated_at: datetime.datetime | None
    sales_reference: None | str | Unset = UNSET
    brand: None | Unset | UUID = UNSET
    service: DataService | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.data_service import DataService # noqa: PLC0415
        id = self.id

        href = self.href

        type_: str = self.type_

        status: str = self.status

        status_reason: None | str
        status_reason = self.status_reason

        network: str = self.network

        location_id = self.location_id

        order_reference: None | str
        order_reference = self.order_reference

        service_id: None | str
        service_id = self.service_id

        end_user: None | str
        end_user = self.end_user

        end_user_name: None | str
        end_user_name = self.end_user_name

        action_required: None | str
        if isinstance(self.action_required, str):
            action_required = self.action_required
        elif isinstance(self.action_required, str):
            action_required = self.action_required
        elif isinstance(self.action_required, str):
            action_required = self.action_required
        else:
            action_required = self.action_required

        tags = self.tags



        ordered_at = self.ordered_at.isoformat()

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        sales_reference: None | str | Unset
        if isinstance(self.sales_reference, Unset):
            sales_reference = UNSET
        else:
            sales_reference = self.sales_reference

        brand: None | str | Unset
        if isinstance(self.brand, Unset):
            brand = UNSET
        elif isinstance(self.brand, UUID):
            brand = str(self.brand)
        else:
            brand = self.brand

        service: dict[str, Any] | None | Unset
        if isinstance(self.service, Unset):
            service = UNSET
        elif isinstance(self.service, DataService):
            service = self.service.to_dict()
        else:
            service = self.service


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "href": href,
            "type": type_,
            "status": status,
            "statusReason": status_reason,
            "network": network,
            "locationId": location_id,
            "orderReference": order_reference,
            "serviceId": service_id,
            "endUser": end_user,
            "endUserName": end_user_name,
            "actionRequired": action_required,
            "tags": tags,
            "orderedAt": ordered_at,
            "updatedAt": updated_at,
        })
        if sales_reference is not UNSET:
            field_dict["salesReference"] = sales_reference
        if brand is not UNSET:
            field_dict["brand"] = brand
        if service is not UNSET:
            field_dict["service"] = service

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_service import DataService # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        href = d.pop("href")

        type_ = check_data_order_summary_type(d.pop("type"))




        status = check_data_order_summary_status(d.pop("status"))




        def _parse_status_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status_reason = _parse_status_reason(d.pop("statusReason"))


        network = check_data_order_summary_network(d.pop("network"))




        location_id = d.pop("locationId")

        def _parse_order_reference(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        order_reference = _parse_order_reference(d.pop("orderReference"))


        def _parse_service_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_id = _parse_service_id(d.pop("serviceId"))


        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        def _parse_end_user_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user_name = _parse_end_user_name(d.pop("endUserName"))


        def _parse_action_required(data: object) -> DataOrderSummaryActionRequiredType1 | DataOrderSummaryActionRequiredType2Type1 | DataOrderSummaryActionRequiredType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                action_required_type_1 = check_data_order_summary_action_required_type_1(data)



                return action_required_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                action_required_type_2_type_1 = check_data_order_summary_action_required_type_2_type_1(data)



                return action_required_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                action_required_type_3_type_1 = check_data_order_summary_action_required_type_3_type_1(data)



                return action_required_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataOrderSummaryActionRequiredType1 | DataOrderSummaryActionRequiredType2Type1 | DataOrderSummaryActionRequiredType3Type1 | None, data)

        action_required = _parse_action_required(d.pop("actionRequired"))


        tags = cast(list[str], d.pop("tags"))


        ordered_at = datetime.datetime.fromisoformat(d.pop("orderedAt"))




        def _parse_updated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))


        def _parse_sales_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sales_reference = _parse_sales_reference(d.pop("salesReference", UNSET))


        def _parse_brand(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_brand_id_type_0 = UUID(data)



                return componentsschemas_brand_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        brand = _parse_brand(d.pop("brand", UNSET))


        def _parse_service(data: object) -> DataService | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                service_type_0 = DataService.from_dict(data)



                return service_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataService | None | Unset, data)

        service = _parse_service(d.pop("service", UNSET))


        data_order_summary = cls(
            id=id,
            href=href,
            type_=type_,
            status=status,
            status_reason=status_reason,
            network=network,
            location_id=location_id,
            order_reference=order_reference,
            service_id=service_id,
            end_user=end_user,
            end_user_name=end_user_name,
            action_required=action_required,
            tags=tags,
            ordered_at=ordered_at,
            updated_at=updated_at,
            sales_reference=sales_reference,
            brand=brand,
            service=service,
        )


        data_order_summary.additional_properties = d
        return data_order_summary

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
