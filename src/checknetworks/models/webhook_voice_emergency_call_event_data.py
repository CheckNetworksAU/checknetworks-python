from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_voice_emergency_call_event_data_service_kind import check_webhook_voice_emergency_call_event_data_service_kind
from ..models.webhook_voice_emergency_call_event_data_service_kind import WebhookVoiceEmergencyCallEventDataServiceKind
from ..models.webhook_voice_emergency_call_event_data_service_type import check_webhook_voice_emergency_call_event_data_service_type
from ..models.webhook_voice_emergency_call_event_data_service_type import WebhookVoiceEmergencyCallEventDataServiceType
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.webhook_voice_emergency_call_event_data_emergency_address_type_0 import WebhookVoiceEmergencyCallEventDataEmergencyAddressType0





T = TypeVar("T", bound="WebhookVoiceEmergencyCallEventData")



@_attrs_define
class WebhookVoiceEmergencyCallEventData:
    """ 
        Attributes:
            service_type (WebhookVoiceEmergencyCallEventDataServiceType):
            service_kind (WebhookVoiceEmergencyCallEventDataServiceKind): Whether the call came from a SIP trunk, a
                residential line, a Teams Direct Routing service or a Voice API application.
            service_id (None | str): The trunk or line's sipUsername, as `GET /trunks` names it, a Teams Direct Routing
                service's `label` or a Voice API application's `id`. Null for a trunk or line with no SIP credential.
            service_name (None | str): The name you gave the trunk or line.
            caller_number (None | str): The number the call presented, in E.164 without the plus. Null when it presented
                none we could read.
            dialled_at (datetime.datetime): When the emergency number was dialled.
            emergency_address (None | WebhookVoiceEmergencyCallEventDataEmergencyAddressType0): The emergency address on
                file for `callerNumber`: what the emergency service is told. Null when the number calling is not one of the
                service's numbers, or has no address. Check it is right.
     """

    service_type: WebhookVoiceEmergencyCallEventDataServiceType
    service_kind: WebhookVoiceEmergencyCallEventDataServiceKind
    service_id: None | str
    service_name: None | str
    caller_number: None | str
    dialled_at: datetime.datetime
    emergency_address: None | WebhookVoiceEmergencyCallEventDataEmergencyAddressType0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.webhook_voice_emergency_call_event_data_emergency_address_type_0 import WebhookVoiceEmergencyCallEventDataEmergencyAddressType0 # noqa: PLC0415
        service_type: str = self.service_type

        service_kind: str = self.service_kind

        service_id: None | str
        service_id = self.service_id

        service_name: None | str
        service_name = self.service_name

        caller_number: None | str
        caller_number = self.caller_number

        dialled_at = self.dialled_at.isoformat()

        emergency_address: dict[str, Any] | None
        if isinstance(self.emergency_address, WebhookVoiceEmergencyCallEventDataEmergencyAddressType0):
            emergency_address = self.emergency_address.to_dict()
        else:
            emergency_address = self.emergency_address


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceType": service_type,
            "serviceKind": service_kind,
            "serviceId": service_id,
            "serviceName": service_name,
            "callerNumber": caller_number,
            "dialledAt": dialled_at,
            "emergencyAddress": emergency_address,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_voice_emergency_call_event_data_emergency_address_type_0 import WebhookVoiceEmergencyCallEventDataEmergencyAddressType0 # noqa: PLC0415
        d = dict(src_dict)
        service_type = check_webhook_voice_emergency_call_event_data_service_type(d.pop("serviceType"))




        service_kind = check_webhook_voice_emergency_call_event_data_service_kind(d.pop("serviceKind"))




        def _parse_service_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_id = _parse_service_id(d.pop("serviceId"))


        def _parse_service_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_name = _parse_service_name(d.pop("serviceName"))


        def _parse_caller_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        caller_number = _parse_caller_number(d.pop("callerNumber"))


        dialled_at = datetime.datetime.fromisoformat(d.pop("dialledAt"))




        def _parse_emergency_address(data: object) -> None | WebhookVoiceEmergencyCallEventDataEmergencyAddressType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                emergency_address_type_0 = WebhookVoiceEmergencyCallEventDataEmergencyAddressType0.from_dict(data)



                return emergency_address_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | WebhookVoiceEmergencyCallEventDataEmergencyAddressType0, data)

        emergency_address = _parse_emergency_address(d.pop("emergencyAddress"))


        webhook_voice_emergency_call_event_data = cls(
            service_type=service_type,
            service_kind=service_kind,
            service_id=service_id,
            service_name=service_name,
            caller_number=caller_number,
            dialled_at=dialled_at,
            emergency_address=emergency_address,
        )


        webhook_voice_emergency_call_event_data.additional_properties = d
        return webhook_voice_emergency_call_event_data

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
