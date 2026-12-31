from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_service_cease_scheduled_event_data_disconnect_kind_type_1 import check_webhook_service_cease_scheduled_event_data_disconnect_kind_type_1
from ..models.webhook_service_cease_scheduled_event_data_disconnect_kind_type_1 import WebhookServiceCeaseScheduledEventDataDisconnectKindType1
from ..models.webhook_service_cease_scheduled_event_data_disconnect_kind_type_2_type_1 import check_webhook_service_cease_scheduled_event_data_disconnect_kind_type_2_type_1
from ..models.webhook_service_cease_scheduled_event_data_disconnect_kind_type_2_type_1 import WebhookServiceCeaseScheduledEventDataDisconnectKindType2Type1
from ..models.webhook_service_cease_scheduled_event_data_disconnect_kind_type_3_type_1 import check_webhook_service_cease_scheduled_event_data_disconnect_kind_type_3_type_1
from ..models.webhook_service_cease_scheduled_event_data_disconnect_kind_type_3_type_1 import WebhookServiceCeaseScheduledEventDataDisconnectKindType3Type1
from ..models.webhook_service_cease_scheduled_event_data_service_type import check_webhook_service_cease_scheduled_event_data_service_type
from ..models.webhook_service_cease_scheduled_event_data_service_type import WebhookServiceCeaseScheduledEventDataServiceType
from ..types import UNSET, Unset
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
            disconnect_kind (None | Unset | WebhookServiceCeaseScheduledEventDataDisconnectKindType1 |
                WebhookServiceCeaseScheduledEventDataDisconnectKindType2Type1 |
                WebhookServiceCeaseScheduledEventDataDisconnectKindType3Type1): What the disconnection will be, as
                `service.disconnected` says it. Null when the carrier did not say. Example: transfer.
            reversal_request_by (datetime.date | None | Unset): The last day to ask for a transfer your end user did not
                authorise to be reversed: 20 business days after `ceaseAt`, ending at midnight in Sydney. Null unless
                `disconnectKind` is `transfer`. Example: 2026-02-23.
     """

    service_type: WebhookServiceCeaseScheduledEventDataServiceType
    service_id: str
    cease_at: datetime.datetime
    carrier_reference: None | str
    disconnect_kind: None | Unset | WebhookServiceCeaseScheduledEventDataDisconnectKindType1 | WebhookServiceCeaseScheduledEventDataDisconnectKindType2Type1 | WebhookServiceCeaseScheduledEventDataDisconnectKindType3Type1 = UNSET
    reversal_request_by: datetime.date | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        service_type: str = self.service_type

        service_id = self.service_id

        cease_at = self.cease_at.isoformat()

        carrier_reference: None | str
        carrier_reference = self.carrier_reference

        disconnect_kind: None | str | Unset
        if isinstance(self.disconnect_kind, Unset):
            disconnect_kind = UNSET
        elif isinstance(self.disconnect_kind, str):
            disconnect_kind = self.disconnect_kind
        elif isinstance(self.disconnect_kind, str):
            disconnect_kind = self.disconnect_kind
        elif isinstance(self.disconnect_kind, str):
            disconnect_kind = self.disconnect_kind
        else:
            disconnect_kind = self.disconnect_kind

        reversal_request_by: None | str | Unset
        if isinstance(self.reversal_request_by, Unset):
            reversal_request_by = UNSET
        elif isinstance(self.reversal_request_by, datetime.date):
            reversal_request_by = self.reversal_request_by.isoformat()
        else:
            reversal_request_by = self.reversal_request_by


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceType": service_type,
            "serviceId": service_id,
            "ceaseAt": cease_at,
            "carrierReference": carrier_reference,
        })
        if disconnect_kind is not UNSET:
            field_dict["disconnectKind"] = disconnect_kind
        if reversal_request_by is not UNSET:
            field_dict["reversalRequestBy"] = reversal_request_by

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


        def _parse_disconnect_kind(data: object) -> None | Unset | WebhookServiceCeaseScheduledEventDataDisconnectKindType1 | WebhookServiceCeaseScheduledEventDataDisconnectKindType2Type1 | WebhookServiceCeaseScheduledEventDataDisconnectKindType3Type1:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disconnect_kind_type_1 = check_webhook_service_cease_scheduled_event_data_disconnect_kind_type_1(data)



                return disconnect_kind_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disconnect_kind_type_2_type_1 = check_webhook_service_cease_scheduled_event_data_disconnect_kind_type_2_type_1(data)



                return disconnect_kind_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disconnect_kind_type_3_type_1 = check_webhook_service_cease_scheduled_event_data_disconnect_kind_type_3_type_1(data)



                return disconnect_kind_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WebhookServiceCeaseScheduledEventDataDisconnectKindType1 | WebhookServiceCeaseScheduledEventDataDisconnectKindType2Type1 | WebhookServiceCeaseScheduledEventDataDisconnectKindType3Type1, data)

        disconnect_kind = _parse_disconnect_kind(d.pop("disconnectKind", UNSET))


        def _parse_reversal_request_by(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reversal_request_by_type_0 = datetime.date.fromisoformat(data)



                return reversal_request_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        reversal_request_by = _parse_reversal_request_by(d.pop("reversalRequestBy", UNSET))


        webhook_service_cease_scheduled_event_data = cls(
            service_type=service_type,
            service_id=service_id,
            cease_at=cease_at,
            carrier_reference=carrier_reference,
            disconnect_kind=disconnect_kind,
            reversal_request_by=reversal_request_by,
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
