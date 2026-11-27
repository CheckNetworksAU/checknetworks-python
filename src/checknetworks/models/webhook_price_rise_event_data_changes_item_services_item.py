from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_price_rise_event_data_changes_item_services_item_service_type import check_webhook_price_rise_event_data_changes_item_services_item_service_type
from ..models.webhook_price_rise_event_data_changes_item_services_item_service_type import WebhookPriceRiseEventDataChangesItemServicesItemServiceType
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="WebhookPriceRiseEventDataChangesItemServicesItem")



@_attrs_define
class WebhookPriceRiseEventDataChangesItemServicesItem:
    """ 
        Attributes:
            subscription_id (UUID): The product subscription that is billed, by its public id.
            service_type (WebhookPriceRiseEventDataChangesItemServicesItemServiceType):
            service_id (None | str): A data service's id or a trunk's `sipUsername`, as the service events name them. Null
                for a subscription not tied to one service.
     """

    subscription_id: UUID
    service_type: WebhookPriceRiseEventDataChangesItemServicesItemServiceType
    service_id: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        subscription_id = str(self.subscription_id)

        service_type: str = self.service_type

        service_id: None | str
        service_id = self.service_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "subscriptionId": subscription_id,
            "serviceType": service_type,
            "serviceId": service_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        subscription_id = UUID(d.pop("subscriptionId"))




        service_type = check_webhook_price_rise_event_data_changes_item_services_item_service_type(d.pop("serviceType"))




        def _parse_service_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_id = _parse_service_id(d.pop("serviceId"))


        webhook_price_rise_event_data_changes_item_services_item = cls(
            subscription_id=subscription_id,
            service_type=service_type,
            service_id=service_id,
        )


        webhook_price_rise_event_data_changes_item_services_item.additional_properties = d
        return webhook_price_rise_event_data_changes_item_services_item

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
