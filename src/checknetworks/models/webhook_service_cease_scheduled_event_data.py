from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_service_cease_scheduled_event_data_service_type import check_webhook_service_cease_scheduled_event_data_service_type
from ..models.webhook_service_cease_scheduled_event_data_service_type import WebhookServiceCeaseScheduledEventDataServiceType
from typing import cast
import datetime






T = TypeVar("T", bound="WebhookServiceCeaseScheduledEventData")



@_attrs_define
class WebhookServiceCeaseScheduledEventData:
    """ 
        Attributes:
            service_type (WebhookServiceCeaseScheduledEventDataServiceType):
            service_id (str): The service id used by the data endpoints. Example: AVC000123456789.
            cease_at (datetime.datetime): When the carrier will cease the service. It stays live, and billed, until then.
            carrier_reference (None | str): The carrier's own reference on its notice. It is an order id, or Opticomm's
                product instance id. Null when the carrier gave none. Example: ORD000000123456.
     """

    service_type: WebhookServiceCeaseScheduledEventDataServiceType
    service_id: str
    cease_at: datetime.datetime
    carrier_reference: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        service_type: str = self.service_type

        service_id = self.service_id

        cease_at = self.cease_at.isoformat()

        carrier_reference: None | str
        carrier_reference = self.carrier_reference


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceType": service_type,
            "serviceId": service_id,
            "ceaseAt": cease_at,
            "carrierReference": carrier_reference,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        service_type = check_webhook_service_cease_scheduled_event_data_service_type(d.pop("serviceType"))




        service_id = d.pop("serviceId")

        cease_at = datetime.datetime.fromisoformat(d.pop("ceaseAt"))




        def _parse_carrier_reference(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        carrier_reference = _parse_carrier_reference(d.pop("carrierReference"))


        webhook_service_cease_scheduled_event_data = cls(
            service_type=service_type,
            service_id=service_id,
            cease_at=cease_at,
            carrier_reference=carrier_reference,
        )


        webhook_service_cease_scheduled_event_data.additional_properties = d
        return webhook_service_cease_scheduled_event_data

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
